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
        { err: "message", superuser: "none" }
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
  refresh();
}());
