# QBitcoin plugin for Cockpit for Linux

**Status: initial read-only source code; not yet tested on a real Linux host.** This is a plugin for the existing [Cockpit Linux administration interface](https://cockpit-project.org/), not a replacement dashboard or a standalone app.

## What is implemented
The `cockpit/qbitcoin/` directory contains `manifest.json`, `index.html` and `qbitcoin.js`. The extension declares a **QBitcoin** navigation entry in Cockpit and displays a responsive status page. The Refresh button runs an unprivileged `systemctl show qbitcoin.service` query on the authenticated host.

The worker card can display service status. **Compute jobs, power, useful heat and rewards are placeholders marked Not connected**. There is no worker API integration, GPU control, Home Assistant integration, wallet, mining or real rewards. No service is installed by this plugin.

## Prerequisites
- Linux host with a supported, functioning installation of Cockpit.
- A user account able to log in to Cockpit and a browser able to reach the host over a trusted network.
- Git and a shell for the installation below.
- Optional: a systemd unit named `qbitcoin.service` to show a meaningful service status. The Python demo alone does **not** provide this unit.

## Install for your own Cockpit user
Open a terminal **on the Linux host** and run:

```sh
git clone https://github.com/initialcomms/qbitcoin.git
cd qbitcoin
mkdir -p "$HOME/.local/share/cockpit/qbitcoin"
cp cockpit/qbitcoin/manifest.json cockpit/qbitcoin/index.html cockpit/qbitcoin/qbitcoin.js "$HOME/.local/share/cockpit/qbitcoin/"
```

If you already cloned the repository, run `git pull` from that checkout and repeat the `mkdir` and `cp` commands. These steps install only the Cockpit UI files for your Linux account; no `sudo` is required. They do not install a QBitcoin worker.

Log out and back into Cockpit, or refresh its browser page, and look for **QBitcoin** in the navigation. A typical Cockpit URL is `https://YOUR-LINUX-HOST:9090`; the hostname and network configuration vary. **Do not expose Cockpit directly to the public internet.**

## Check installation
On the Linux host, verify the installed files:

```sh
ls -l "$HOME/.local/share/cockpit/qbitcoin/"
systemctl show qbitcoin.service --property=LoadState,ActiveState,SubState --no-pager
```

Expected files: `manifest.json`, `index.html`, `qbitcoin.js`. The systemd command may report `LoadState=not-found`, which is expected if the QBitcoin worker has not been installed as a systemd service. In that case, the plugin should report **Not installed**; this is not proof that the extension failed.

## Troubleshooting
- **No QBitcoin menu:** verify the files are under the **same user's** `~/.local/share/cockpit/qbitcoin/` directory; log out and in; check the installed Cockpit version and browser developer console. Some Cockpit deployments use different package lookup paths or policies.
- **Page loads but worker says Not installed:** the extension expects a unit named `qbitcoin.service`; it does not create one. This is normal for the existing Python demo.
- **Unavailable or error:** test the `systemctl show` command as the logged-in user; check Cockpit connection and host permissions. The extension intentionally does not request elevated privileges.
- **No live GPU, power or reward values:** these integrations have not been built yet. Do not treat the placeholder cards as telemetry.
- **Can't access port 9090:** verify Cockpit is installed/running, the correct host is used and access is permitted on your trusted network. Follow your distribution's Cockpit setup instructions.

## Uninstall
For a per-user installation:

```sh
rm -r "$HOME/.local/share/cockpit/qbitcoin"
```

Only run that command if the directory contains the three QBitcoin plugin files you intend to remove. Log out/in to refresh Cockpit. This does not remove any QBitcoin worker or other Cockpit packages.

## Developer integration roadmap
1. Test this read-only extension on an actual Linux host and supported Cockpit version.
2. Provide a stable, authenticated, least-privilege worker status API and connect the cards.
3. Add permission-checked controls, logging and safe shutdown/draining.
4. Add opt-in GPU, measured energy, heat and Home Assistant integration.
5. Package, test and document distro-specific installation paths.

Avoid unrestricted command execution, leaking credentials, invented live data or public exposure of Cockpit.
