# QBitcoin first-node Cockpit controls (experimental)

This installs a **local-only** Python coordinator as a systemd **user** service and copies the QBitcoin extension into the existing Cockpit for Linux UI. The coordinator is not a production network, AI worker, blockchain, wallet, or real rewards system.

On Ubuntu, first install Cockpit if necessary:

```bash
sudo apt update && sudo apt install -y cockpit
sudo systemctl enable --now cockpit.socket
```

With a QBitcoin clone already in `~/qbitcoin`, run:

```bash
cd ~/qbitcoin
git pull --ff-only
bash deploy/setup-first-node.sh
```

Open `https://YOUR-UBUNTU-LAN-IP:9090` from a trusted device, log in with your Ubuntu account, select **QBitcoin**, and press **Start coordinator**. The dashboard shows registered node entries and verified *demo* jobs; use **Stop coordinator** to stop the process. The local worker service and the coordinator are separate, so worker metrics may still show unavailable.

The coordinator listens on **127.0.0.1:8765 only**, so other computers cannot connect yet. This is intentional: the old HTTP/token coordinator is not safe to expose to other machines or the internet. Multi-machine testing should use the separately documented mutually authenticated TLS demo after independent security review.

The setup preserves an existing token in `~/.config/qbitcoin/coordinator-token`, creates `~/.config/systemd/user/qbitcoin-coordinator.service`, and copies the extension to `~/.local/share/cockpit/qbitcoin/`. It does not start the coordinator automatically. The user service runs only during the user login session unless you configure lingering separately.

If the coordinator does not start, run `systemctl --user status qbitcoin-coordinator.service` and `journalctl --user -u qbitcoin-coordinator.service -n 40 --no-pager`. If the Cockpit page does not refresh, sign out and back in or hard-refresh your browser. Do not post the token or private keys to an issue.

**Security note:** the prototype passes its demo token as a command-line argument, potentially visible to local process inspection. Treat it as a disposable test secret. Do not use for sensitive workloads, internet access, or actual monetary transfers. This integration has not yet been tested on the user's Ubuntu host.
