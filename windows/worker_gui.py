"""QBitcoin Windows local-only demo worker GUI. No real mining or payouts."""
import hashlib
import json
import queue
import socket
import threading
import time
import tkinter as tk
from tkinter import ttk
from urllib.request import Request, urlopen

def request(token, path, data):
    req = Request("http://127.0.0.1:8765" + path,
                  data=json.dumps(data).encode(),
                  headers={"Content-Type": "application/json", "X-QBitcoin-Token": token},
                  method="POST")
    with urlopen(req, timeout=5) as response:
        return json.load(response)

class App:
    def __init__(self, root):
        self.root = root
        root.title("QBitcoin Windows Test Worker")
        root.geometry("530x330")
        self.token = tk.StringVar()
        self.name = tk.StringVar(value=socket.gethostname())
        self.jobs = tk.StringVar(value="5")
        self.events = queue.Queue()
        self.busy = False
        self.stop = threading.Event()
        for label, variable, hidden in [("Node name", self.name, False), ("Coordinator test token", self.token, True), ("Jobs (1-100)", self.jobs, False)]:
            frame = ttk.Frame(root, padding=6)
            frame.pack(fill="x")
            ttk.Label(frame, text=label, width=23).pack(side="left")
            ttk.Entry(frame, textvariable=variable, show="*" if hidden else "").pack(side="left", fill="x", expand=True)
        ttk.Label(root, text="Localhost demo only: coordinator must run on this Windows PC.").pack(pady=4)
        row = ttk.Frame(root)
        row.pack()
        self.start = ttk.Button(row, text="Run test jobs", command=self.run)
        self.start.pack(side="left", padx=5)
        ttk.Button(row, text="Stop after current job", command=self.stop.set).pack(side="left", padx=5)
        self.log = tk.Text(root, height=9, state="disabled")
        self.log.pack(fill="both", expand=True, padx=10, pady=8)
        root.after(100, self.poll)

    def write(self, message):
        self.log.configure(state="normal")
        self.log.insert("end", message + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def run(self):
        if self.busy:
            return
        try:
            count = int(self.jobs.get())
            if not 1 <= count <= 100:
                raise ValueError()
        except ValueError:
            self.write("Jobs must be an integer from 1 to 100.")
            return
        token = self.token.get().strip()
        if len(token) < 16:
            self.write("Enter your local coordinator test token (16+ characters).")
            return
        name = self.name.get().strip() or "windows-node"
        self.busy = True
        self.start.configure(state="disabled")
        self.stop.clear()
        threading.Thread(target=self.worker, args=(token, name, count), daemon=True).start()

    def worker(self, token, name, count):
        try:
            node_id = request(token, "/register", {"name": name})["node_id"]
            self.events.put("Registered " + name)
            for index in range(count):
                if self.stop.is_set():
                    self.events.put("Stopped.")
                    break
                job = request(token, "/work", {"node_id": node_id})
                digest = hashlib.sha256(job["challenge"].encode()).hexdigest()
                result = request(token, "/result", {"node_id": node_id, "job_id": job["job_id"], "digest": digest})
                self.events.put("Job %d: %s" % (index + 1, "verified" if result.get("verified") else "not verified"))
                time.sleep(0.2)
        except Exception as exc:
            self.events.put("Error: " + str(exc))
        finally:
            self.events.put(None)

    def poll(self):
        while not self.events.empty():
            message = self.events.get_nowait()
            if message is None:
                self.busy = False
                self.start.configure(state="normal")
            else:
                self.write(message)
        self.root.after(100, self.poll)

if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
