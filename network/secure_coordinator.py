#!/usr/bin/env python3
"""QBitcoin 1.0.3 mTLS LAN coordinator; demonstration only."""
import argparse, hashlib, hmac, json, secrets, ssl, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
lock=threading.Lock()
nodes={}
jobs={}
class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args): pass
    def reply(self, code, obj):
        body=json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(body)))
        self.end_headers();self.wfile.write(body)
    def identity(self):
        cert=self.connection.getpeercert(binary_form=True)
        return hashlib.sha256(cert).hexdigest() if cert else None
    def do_GET(self):
        if self.path!="/status":return self.reply(404,{"error":"Not found"})
        with lock:
            return self.reply(200,{"nodes":list(nodes.values()),"verified_jobs":sum(j["done"] for j in jobs.values())})
    def do_POST(self):
        if self.path not in ("/register","/work","/result"):return self.reply(404,{"error":"Not found"})
        try:
            size=int(self.headers.get("Content-Length","-1"))
            if not 0<=size<=2048:raise ValueError()
            body=json.loads(self.rfile.read(size))
            if not isinstance(body,dict):raise ValueError()
        except (ValueError,TypeError):
            return self.reply(400,{"error":"Invalid request"})
        peer=self.identity()
        if not peer:return self.reply(403,{"error":"Client certificate required"})
        with lock:
            if self.path=="/register":
                name=str(body.get("name","node"))[:64]
                nodes[peer]={"id":peer[:16],"name":name,"completed":nodes.get(peer,{}).get("completed",0),"last_seen":time.time()}
                return self.reply(200,{"node_id":peer[:16]})
            if peer not in nodes:return self.reply(403,{"error":"Register first"})
            nodes[peer]["last_seen"]=time.time()
            if self.path=="/work":
                job_id=secrets.token_hex(12);challenge=secrets.token_hex(24)
                jobs[job_id]={"owner":peer,"challenge":challenge,"done":False}
                return self.reply(200,{"job_id":job_id,"challenge":challenge})
            job=jobs.get(body.get("job_id"))
            if not job or job["owner"]!=peer or job["done"]:
                return self.reply(409,{"error":"Unknown, completed, or unowned job"})
            expected=hashlib.sha256(job["challenge"].encode()).hexdigest()
            if not hmac.compare_digest(str(body.get("digest","")),expected):
                return self.reply(422,{"error":"Incorrect result"})
            job["done"]=True;job.pop("challenge",None);nodes[peer]["completed"]+=1
            return self.reply(200,{"verified":True,"completed":nodes[peer]["completed"]})
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--host",default="127.0.0.1")
    p.add_argument("--port",type=int,default=8766)
    p.add_argument("--cert",required=True)
    p.add_argument("--key",required=True)
    p.add_argument("--ca",required=True)
    a=p.parse_args()
    ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.minimum_version=ssl.TLSVersion.TLSv1_2
    ctx.load_cert_chain(a.cert,a.key)
    ctx.load_verify_locations(cafile=a.ca)
    ctx.verify_mode=ssl.CERT_REQUIRED
    http=ThreadingHTTPServer((a.host,a.port),Handler)
    http.socket=ctx.wrap_socket(http.socket,server_side=True)
    print("Secure QBitcoin demo listening on",a.host,a.port,flush=True)
    http.serve_forever()
