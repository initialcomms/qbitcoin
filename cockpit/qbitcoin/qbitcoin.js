"use strict";
(function () {
  const status = document.getElementById("service");
  const detail = document.getElementById("service-detail");
  const error = document.getElementById("error");
  async function refresh() {
    status.textContent = "Checking…";
    error.textContent = "";
    try {
      // Cockpit executes this on the authenticated host, without superuser elevation.
      const output = await cockpit.spawn(
        ["systemctl", "show", "qbitcoin.service", "--property=LoadState,ActiveState,SubState", "--no-pager"],
        { err: "message", superuser: false }
      );
      const fields = Object.fromEntries(output.trim().split("\n").map(line => {
        const i = line.indexOf("="); return [line.slice(0, i), line.slice(i + 1)];
      }));
      if (fields.LoadState === "not-found") {
        status.textContent = "Not installed";
        detail.textContent = "qbitcoin.service was not found on this host.";
      } else {
        status.textContent = fields.ActiveState || "Unknown";
        detail.textContent = "Systemd: " + (fields.SubState || "unknown") + " · " + (fields.LoadState || "unknown");
      }
    } catch (e) {
      status.textContent = "Unavailable";
      detail.textContent = "Could not query local systemd service.";
      error.textContent = String(e.message || e);
    }
  }
  document.getElementById("refresh").addEventListener("click", refresh);
  async function telemetry() {
    try {
      const d = JSON.parse(await cockpit.spawn(["cat", "/run/qbitcoin/status.json"], {superuser:false,err:"message"}));
      if (!Number.isFinite(d.timestamp) || Math.abs(Date.now()/1000-d.timestamp)>20) throw Error("Stale telemetry");
      document.getElementById("jobs").textContent = d.completed + " completed";
      document.getElementById("queued").textContent = d.queued + " queued";
      document.getElementById("credits").textContent = d.credits;
      document.getElementById("resources").textContent = d.host + " · " + d.cpu_threads + " threads · load " + d.load.toFixed(2) + " · RAM " + d.ram_used_pct + "% of " + d.ram_gib + " GiB · uptime " + d.uptime + "s";
      document.getElementById("gpu").textContent = "NVIDIA GPU: " + d.gpu;
    } catch(e) {
      for (const id of ["jobs","credits","resources"]) document.getElementById(id).textContent = "Unavailable";
      for (const id of ["queued","gpu"]) document.getElementById(id).textContent = "";
    }
  }
  document.getElementById("test").addEventListener("click", async () => {
    const b = document.getElementById("test");
    b.disabled = true;
    try {
      await cockpit.spawn(["systemctl","kill","--kill-whom=main","--signal=USR1","qbitcoin.service"], {superuser:"require",err:"message"});
      error.textContent = "Test requested; wait for the next worker poll.";
    } catch(e) { error.textContent = String(e.message || e); }
    finally { b.disabled = false; }
  });

  // Local coordinator controls. This user-level service binds to loopback only.
  const coord = document.getElementById("coordinator");
  const coordInfo = document.getElementById("coordinator-detail");
  const nodes = document.getElementById("coordinator-nodes");
  const coordJobs = document.getElementById("coordinator-jobs");
  async function coordinatorRefresh() {
    try {
      const output = await cockpit.spawn(["systemctl","--user","show","qbitcoin-coordinator.service","--property=LoadState,ActiveState,SubState","--no-pager"], {superuser:false,err:"message"});
      const fields = Object.fromEntries(output.trim().split("\n").map(line => {
        const i=line.indexOf("="); return [line.slice(0,i),line.slice(i+1)];
      }));
      coord.textContent = fields.LoadState==="not-found" ? "Not configured" : (fields.ActiveState || "Unknown");
      coordInfo.textContent = fields.LoadState==="not-found" ? "Run the coordinator setup instructions first." : "User service: "+(fields.SubState || "unknown");
      if (fields.ActiveState!=="active") { nodes.textContent="Unavailable"; coordJobs.textContent="Unavailable"; return; }
      // Token is read only by a local process on this authenticated host, never returned to the browser.
      const raw = await cockpit.spawn(["python3","-c",
        "import json,pathlib,urllib.request; p=pathlib.Path.home()/'.config/qbitcoin/coordinator-token'; t=p.read_text().strip(); r=urllib.request.Request('http://127.0.0.1:8765/status',headers={'X-QBitcoin-Token':t}); print(urllib.request.urlopen(r,timeout=3).read().decode())"
      ], {superuser:false,err:"message"});
      const data=JSON.parse(raw);
      nodes.textContent = Array.isArray(data.nodes) ? String(data.nodes.length) : "Unavailable";
      coordJobs.textContent = Array.isArray(data.jobs) ? String(data.jobs.filter(j=>j.status==="verified").length) : "Unavailable";
    } catch(e) {
      coord.textContent="Unavailable"; nodes.textContent="Unavailable"; coordJobs.textContent="Unavailable";
      coordInfo.textContent="Coordinator service or local status unavailable: "+String(e.message||e);
    }
  }
  async function coordinatorAction(action) {
    const start=document.getElementById("coordinator-start"), stop=document.getElementById("coordinator-stop");
    start.disabled=true;stop.disabled=true;
    try {
      await cockpit.spawn(["systemctl","--user",action,"qbitcoin-coordinator.service"], {superuser:false,err:"message"});
      error.textContent="Coordinator "+action+" requested.";
    } catch(e) { error.textContent=String(e.message||e); }
    finally {start.disabled=false;stop.disabled=false;await coordinatorRefresh();}
  }
  document.getElementById("coordinator-start").addEventListener("click",()=>coordinatorAction("start"));
  document.getElementById("coordinator-stop").addEventListener("click",()=>coordinatorAction("stop"));
  document.getElementById("refresh").addEventListener("click",coordinatorRefresh);
  coordinatorRefresh();
  setInterval(coordinatorRefresh,10000);
  refresh();
  telemetry();
  setInterval(telemetry, 5000);
}());
