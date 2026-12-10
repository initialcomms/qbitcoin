#!/usr/bin/env python3
"""QBitcoin LAN proof-of-compute coordinator (demo, no cryptocurrency)."""
import argparse, hashlib, hmac, json, secrets, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

LOCK=threading.Lock()
STATE={"nodes":{},"jobs":{}}
TOKEN=""
def authorized(handler):
    return hmac.compare_digest(handler.headers.get("X-QBitcoin-Token",""), TOKEN)
class Handler(BaseHTTPRequestHandler):
    def send(self,code,data):
        raw=json.dumps(data).encode()
        self.send_response(code);self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(raw)));self.end_headers();self.wfile.write(raw)
    def do_GET(self):
        if not authorized(self):return self.send(401,{"error":"Unauthorized"})
        with LOCK:
            if self.path=="/status":
                return self.send(200,{"nodes":list(STATE["nodes"].values()),"jobs":list(STATE["jobs"].values())})
        self.send(404,{"error":"Not found"})
    def do_POST(self):
        if not authorized(self):return self.send(401,{"error":"Unauthorized"})
        try:
            length=int(self.headers.get("Content-Length","0"))
            if length>4096 or length<0:raise ValueError("Invalid length")
            data=json.loads(self.rfile.read(length))
            if not isinstance(data,dict):raise ValueError("Object expected")
        except (ValueError,TypeError,json.JSONDecodeError):
            return self.send(400,{"error":"Invalid JSON"})
        with LOCK:
            if self.path=="/register":
                name=str(data.get("name","node"))[:60]
                node_id=secrets.token_hex(8)
                STATE["nodes"][node_id]={"id":node_id,"name":name,"last_seen":time.time(),"completed":0}
                return self.send(200,{"node_id":node_id})
            node=STATE["nodes"].get(data.get("node_id"))
            if not node:return self.send(403,{"error":"Register first"})
            node["last_seen"]=time.time()
            if self.path=="/work":
                job_id=secrets.token_hex(8);challenge=secrets.token_hex(16)
                job={"id":job_id,"node_id":node["id"],"challenge":challenge,"status":"assigned"}
                STATE["jobs"][job_id]=job
                return self.send(200,{"job_id":job_id,"challenge":challenge})
            if self.path=="/result":
                job=STATE["jobs"].get(data.get("job_id"))
                if not job or job["node_id"]!=node["id"] or job["status"]!="assigned":
                    return self.send(409,{"error":"Unknown, completed or unowned job"})
                expected=hashlib.sha256(job["challenge"].encode()).hexdigest()
                if not hmac.compare_digest(str(data.get("digest","")),expected):
                    return self.send(422,{"error":"Invalid result"})
                job["status"]="verified";job.pop("challenge",None);node["completed"]+=1
                return self.send(200,{"verified":True,"completed":node["completed"]})
        self.send(404,{"error":"Not found"})
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--host",default="127.0.0.1",help="Use 0.0.0.0 only on trusted LAN")
    p.add_argument("--port",type=int,default=8765)
    p.add_argument("--token",required=True,help="Shared demo token, do not expose publicly")
    a=p.parse_args()
    if len(a.token)<16:p.error("Token must be at least 16 characters")
    TOKEN=a.token
    print("QBitcoin LAN coordinator on",a.host,a.port,flush=True)
    ThreadingHTTPServer((a.host,a.port),Handler).serve_forever()
