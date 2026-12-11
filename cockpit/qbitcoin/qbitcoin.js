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
  refresh();
  telemetry();
  setInterval(telemetry, 5000);
}());
