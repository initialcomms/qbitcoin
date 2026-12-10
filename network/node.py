#!/usr/bin/env python3
"""QBitcoin LAN demo worker. Performs verified SHA-256 tasks only."""
import argparse,hashlib,json,time,urllib.request,urllib.error
def call(base,token,path,payload):
    req=urllib.request.Request(base+path,data=json.dumps(payload).encode(),headers={"Content-Type":"application/json","X-QBitcoin-Token":token},method="POST")
    with urllib.request.urlopen(req,timeout=10) as r:return json.load(r)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--server",required=True,help="e.g. http://192.168.1.10:8765")
    p.add_argument("--token",required=True)
    p.add_argument("--name",default="linux-node")
    p.add_argument("--jobs",type=int,default=5)
    a=p.parse_args()
    if not a.server.startswith("http://"):p.error("LAN demo uses http:// only; never expose to internet")
    if not 1<=a.jobs<=1000:p.error("--jobs must be 1..1000")
    base=a.server.rstrip("/")
    node_id=call(base,a.token,"/register",{"name":a.name})["node_id"]
    print("Registered",a.name,node_id,flush=True)
    for i in range(a.jobs):
        job=call(base,a.token,"/work",{"node_id":node_id})
        digest=hashlib.sha256(job["challenge"].encode()).hexdigest()
        result=call(base,a.token,"/result",{"node_id":node_id,"job_id":job["job_id"],"digest":digest})
        print("Job",i+1,"verified:",result["verified"],flush=True)
        time.sleep(.2)
