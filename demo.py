from engine import Energy,Scheduler
import hashlib,json
print('Energy example:',json.dumps(Energy(5000,8,.20,.18,0,5,.06,.9,8).evaluate(),indent=2))
s=Scheduler(':memory:')
for name,gpu,ram in [('mini-pc',0,8),('gpu-a',12,32),('gpu-b',24,64)]:s.heartbeat(name,gpu,ram,100)
s.submit('public test workload',gpu=16,approved=True)
for name in ['mini-pc','gpu-a','gpu-b']:
    job=s.claim(name)
    if job:
        s.complete(name,job['id'],job['token'],hashlib.sha256(job['payload'].encode()).hexdigest());print('Completed by',name)
print('Demo credits:',s.balances())
