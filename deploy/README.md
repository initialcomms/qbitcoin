# QBitcoin 1.0.14 local worker prototype
On Ubuntu, from the repository checkout:
```sh
git pull
sudo install -d -m 755 /opt/qbitcoin
sudo install -m 644 worker.py engine.py /opt/qbitcoin/
sudo install -m 644 deploy/qbitcoin.service /etc/systemd/system/qbitcoin.service
sudo systemctl daemon-reload
sudo systemctl enable qbitcoin.service
sudo systemctl restart qbitcoin.service
systemctl status qbitcoin.service --no-pager
```
Refresh the existing Cockpit QBitcoin page. The service status should show active.
Stop/start using sudo systemctl stop qbitcoin.service or sudo systemctl start qbitcoin.service, or Cockpit's existing Services page with appropriate permissions.
Logs: journalctl -u qbitcoin.service -n 30 --no-pager (sudo if needed).
The worker polls a local SQLite queue and executes approved deterministic hash test jobs only. No jobs are automatically submitted. GPU execution, network communication, live telemetry, wallet and dedicated plugin controls are not implemented. CPU usage is capped at 25% of one core. No real host testing has been performed.
