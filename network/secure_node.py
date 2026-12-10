#!/usr/bin/env python3
"""QBitcoin 1.0.3 mTLS LAN worker; SHA-256 tasks only."""
import argparse, hashlib, json, ssl, urllib.request
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--server",required=True,help="https://HOSTNAME:8766")
    p.add_argument("--ca",required=True)
    p.add_argument("--cert",required=True)
    p.add_argument("--key",required=True)
    p.add_argument("--name",default="linux-node")
    p.add_argument("--jobs",type=int,default=5)
    a=p.parse_args()
    if not a.server.startswith("https://"):p.error("HTTPS is required")
    if not 1<=a.jobs<=1000:p.error("--jobs must be 1..1000")
    ctx=ssl.create_default_context(cafile=a.ca)
    ctx.minimum_version=ssl.TLSVersion.TLSv1_2
    ctx.load_cert_chain(a.cert,a.key)
    def post(path,data):
        req=urllib.request.Request(a.server.rstrip("/")+path,
            data=json.dumps(data).encode(),headers={"Content-Type":"application/json"},method="POST")
        with urllib.request.urlopen(req,context=ctx,timeout=10) as resp:return json.load(resp)
    node=post("/register",{"name":a.name})
    print("Authenticated node:",node["node_id"])
    for i in range(a.jobs):
        work=post("/work",{})
        digest=hashlib.sha256(work["challenge"].encode()).hexdigest()
        result=post("/result",{"job_id":work["job_id"],"digest":digest})
        print("Job",i+1,"verified:",result["verified"])
if __name__=="__main__":main()
