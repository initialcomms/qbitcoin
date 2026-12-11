"""Local experimental worker; no network, GPU execution or monetary rewards."""
import hashlib, os, shutil, signal, socket, threading
from pathlib import Path
from engine import Scheduler
stop = threading.Event()
def main():
    signal.signal(signal.SIGTERM, lambda *_: stop.set())
    signal.signal(signal.SIGINT, lambda *_: stop.set())
    path = Path(os.environ.get("QBITCOIN_DB", "network.db"))
    s = Scheduler(str(path))
    node = socket.gethostname()
    ram = os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE") // 2**30
    disk = shutil.disk_usage(path.parent).free // 2**30
    print(f"Local test worker: {node}; CPU threads={os.cpu_count()}, RAM={ram} GiB; GPU execution disabled", flush=True)
    try:
        while not stop.is_set():
            s.heartbeat(node, 0, ram, disk)
            job = s.claim(node)
            if job:
                s.complete(node, job["id"], job["token"], hashlib.sha256(job["payload"].encode()).hexdigest())
                print(f"Completed local test job {job['id']}", flush=True)
            stop.wait(5)
    finally:
        s.heartbeat(node, 0, ram, disk, enabled=False)
        s.db.close()
if __name__ == "__main__":
    main()
