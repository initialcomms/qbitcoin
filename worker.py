"""Local experimental worker; no network, GPU execution or monetary rewards."""
import json, time, subprocess, hashlib, os, shutil, signal, socket, threading
from pathlib import Path
from engine import Scheduler
stop = threading.Event()
test = threading.Event()
def main():
    signal.signal(signal.SIGTERM, lambda *_: stop.set())
    signal.signal(signal.SIGINT, lambda *_: stop.set())
    signal.signal(signal.SIGUSR1, lambda *_: test.set())
    started = time.monotonic()
    path = Path(os.environ.get("QBITCOIN_DB", "network.db"))
    s = Scheduler(str(path))
    node = socket.gethostname()
    ram = os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE") // 2**30
    disk = shutil.disk_usage(path.parent).free // 2**30
    print(f"Local test worker: {node}; CPU threads={os.cpu_count()}, RAM={ram} GiB; GPU execution disabled", flush=True)
    snapshot = Path("/run/qbitcoin/status.json")
    try:
        gpu = subprocess.run(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader"], capture_output=True, text=True, timeout=3)
        gpus = gpu.stdout.strip() if gpu.returncode == 0 else "Unavailable"
    except (OSError, subprocess.TimeoutExpired):
        gpus = "Unavailable"
    try:
        while not stop.is_set():
            s.heartbeat(node, 0, ram, disk)
            if test.is_set():
                test.clear()
                s.submit("QBitcoin local test", approved=True)
            job = s.claim(node)
            if job:
                s.complete(node, job["id"], job["token"], hashlib.sha256(job["payload"].encode()).hexdigest())
                print(f"Completed local test job {job['id']}", flush=True)
            if snapshot.parent.is_dir():
                counts = dict(s.db.execute("SELECT status, COUNT(*) FROM jobs GROUP BY status"))
                mem = dict(line.split(":", 1) for line in Path("/proc/meminfo").read_text().splitlines() if ":" in line)
                total = int(mem["MemTotal"].split()[0])
                available = int(mem["MemAvailable"].split()[0])
                data = dict(host=node, cpu_threads=os.cpu_count(), load=os.getloadavg()[0], ram_used_pct=round(100*(total-available)/total,1), ram_gib=ram, gpu=gpus, uptime=int(time.monotonic()-started), completed=counts.get("done",0), queued=counts.get("queued",0), credits=s.balances().get(node,0), timestamp=time.time())
                tmp = snapshot.with_suffix(".tmp")
                tmp.write_text(json.dumps(data))
                tmp.chmod(0o644)
                tmp.replace(snapshot)
            stop.wait(5)
    finally:
        s.heartbeat(node, 0, ram, disk, enabled=False)
        s.db.close()
if __name__ == "__main__":
    main()
