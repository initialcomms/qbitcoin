# QBitcoin 1.0.3 — secure LAN prototype (mTLS)

This prototype uses Python's standard-library TLS implementation, a private local certificate authority, unique client certificates per node, server certificate validation, and client-certificate-bound task ownership. It **does not** implement AI inference, actual mining, secure workload isolation, wallet security, or quantum-resistant cryptography.

## Certificate setup (OpenSSL)

Run on a trusted administration computer in a private folder, with `umask 077`. **Never commit any private keys or generated certificates to GitHub.** The commands below are for a short-lived lab CA, not a production PKI.

```bash
mkdir -p qbitcoin-certs && cd qbitcoin-certs
umask 077
openssl req -x509 -newkey rsa:3072 -nodes -days 30 -keyout ca.key -out ca.crt -subj "/CN=QBitcoin Lab CA" -addext "basicConstraints=critical,CA:TRUE"
openssl req -newkey rsa:3072 -nodes -keyout server.key -out server.csr -subj "/CN=qbitcoin-coordinator"
printf 'subjectAltName=DNS:qbitcoin-coordinator,IP:192.168.1.10\nextendedKeyUsage=serverAuth\n' > server.ext
openssl x509 -req -in server.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out server.crt -days 7 -sha256 -extfile server.ext
openssl req -newkey rsa:3072 -nodes -keyout node1.key -out node1.csr -subj "/CN=node1"
printf 'extendedKeyUsage=clientAuth\n' > client.ext
openssl x509 -req -in node1.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out node1.crt -days 7 -sha256 -extfile client.ext
```

Replace `192.168.1.10` with your coordinator's actual LAN IP **before issuing the server certificate**. For each additional node, generate a **new private key and CSR** and sign with the same CA, using a different node name. Do not reuse node1.key across computers.

On the coordinator, securely copy only `ca.crt`, `server.crt`, and `server.key`. On each worker, securely copy `ca.crt`, its own `nodeN.crt` and `nodeN.key`. Keep `ca.key` offline and private.

## Start coordinator (on trusted LAN)

```bash
python3 network/secure_coordinator.py --host 0.0.0.0 --port 8766 --ca ca.crt --cert server.crt --key server.key
```

## Start workers (on each Linux machine)

```bash
python3 network/secure_node.py --server https://192.168.1.10:8766 --ca ca.crt --cert node1.crt --key node1.key --name linux-pc-1 --jobs 20
```

The hostname or IP in `--server` **must match** the server certificate's subjectAltName. Each worker uses its own certificate. Failed or untrusted certificates are rejected during TLS handshake.

## Scope and limitations

Keep port 8766 restricted to your trusted LAN; do not port-forward. mTLS encrypts traffic and authenticates certificates but does not sandbox jobs, prevent malicious authenticated clients, implement rate limits, revoke certificates, persist jobs, or make compute rewards trustworthy. The status endpoint reveals node information to any trusted client certificate. The previous unencrypted scripts remain available for historical demonstration but should not be used for new tests. This lab CA uses RSA certificates and is **not quantum-resistant**. Before any public deployment, add certificate revocation, enrollment, persistent identity, audit logs, resource limits, secure workload execution, and security review.
