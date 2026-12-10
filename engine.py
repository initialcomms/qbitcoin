"""Experimental local scheduler. All monetary values are GBP, energy in kWh."""
from dataclasses import dataclass
import math, sqlite3, time, secrets, hashlib
@dataclass(frozen=True)
class Energy:
    watts: float
    hours: float
    import_price: float
    export_price: float
    solar_kw: float
    heat_demand_kw: float
    gas_price: float
    gas_efficiency: float
    revenue: float
    wear: float=0
    def evaluate(self):
        vals=vars(self)
        if any(not math.isfinite(v) or v<0 for v in vals.values()) or not 0<self.gas_efficiency<=1: raise ValueError('invalid energy inputs')
        kw=self.watts/1000
        solar=min(kw,self.solar_kw)*self.hours
        grid=kw*self.hours-solar
        heat=min(kw,self.heat_demand_kw)*self.hours
        cost=grid*self.import_price+solar*self.export_price
        avoided=heat*self.gas_price/self.gas_efficiency
        net=self.revenue+avoided-cost-self.wear
        return dict(grid_kwh=grid,solar_kwh=solar,useful_heat_kwh=heat,cost=cost,avoided=avoided,net=net,run=net>0)
class Scheduler:
    def __init__(self,path='network.db',clock=time.time):
        self.db=sqlite3.connect(path); self.clock=clock
        self.db.executescript('''CREATE TABLE IF NOT EXISTS nodes(id TEXT PRIMARY KEY,gpu INTEGER,ram INTEGER,disk INTEGER,seen REAL,enabled INTEGER);
        CREATE TABLE IF NOT EXISTS jobs(id INTEGER PRIMARY KEY,payload TEXT,gpu INTEGER,ram INTEGER,disk INTEGER,status TEXT DEFAULT 'queued',worker TEXT,lease REAL,token TEXT,result TEXT);
        CREATE TABLE IF NOT EXISTS credits(job INTEGER PRIMARY KEY,worker TEXT,amount INTEGER);''')
    def heartbeat(self,node,gpu,ram,disk,enabled=True):
        if any(type(v)!=int or v<0 for v in (gpu,ram,disk)): raise ValueError('invalid capacity')
        with self.db:self.db.execute('INSERT OR REPLACE INTO nodes VALUES(?,?,?,?,?,?)',(node,gpu,ram,disk,self.clock(),int(enabled)))
    def submit(self,payload,gpu=0,ram=0,disk=0,classification='public',approved=False):
        if classification!='public' or approved is not True: raise PermissionError('only approved public test jobs')
        if not isinstance(payload,str) or not 0<len(payload)<=16000 or any(type(v)!=int or v<0 for v in (gpu,ram,disk)): raise ValueError('invalid job')
        with self.db:return self.db.execute('INSERT INTO jobs(payload,gpu,ram,disk) VALUES(?,?,?,?)',(payload,gpu,ram,disk)).lastrowid
    def claim(self,node,seconds=60):
        if not 1<=seconds<=3600: raise ValueError('invalid lease')
        now=self.clock()
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            self.db.execute("UPDATE jobs SET status='queued',worker=NULL,token=NULL WHERE status='running' AND lease<=?",(now,))
            n=self.db.execute('SELECT gpu,ram,disk FROM nodes WHERE id=? AND enabled=1 AND seen>?',(node,now-90)).fetchone()
            if not n or self.db.execute("SELECT 1 FROM jobs WHERE worker=? AND status='running'",(node,)).fetchone():return None
            j=self.db.execute("SELECT id,payload FROM jobs WHERE status='queued' AND gpu<=? AND ram<=? AND disk<=? ORDER BY id LIMIT 1",n).fetchone()
            if not j:return None
            token=secrets.token_hex(16)
            self.db.execute("UPDATE jobs SET status='running',worker=?,lease=?,token=? WHERE id=?",(node,now+seconds,token,j[0]))
            return dict(id=j[0],payload=j[1],token=token)
    def complete(self,node,job,token,result):
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            row=self.db.execute("SELECT payload FROM jobs WHERE id=? AND worker=? AND token=? AND status='running' AND lease>?",(job,node,token,self.clock())).fetchone()
            if not row:raise ValueError('invalid or expired lease')
            if result!=hashlib.sha256(row[0].encode()).hexdigest():raise ValueError('incorrect result')
            self.db.execute("UPDATE jobs SET status='done',result=? WHERE id=?",(result,job))
            self.db.execute('INSERT INTO credits VALUES(?,?,1)',(job,node))
    def balances(self):return dict(self.db.execute('SELECT worker,SUM(amount) FROM credits GROUP BY worker'))
