# QBitcoin emergency node isolation — design proposal

Status: Proposed; not implemented or deployed.

## Principle
International participation is permitted subject to applicable law and sanctions. Enforce behaviour-based controls, not nationality-based bans. Every node must have a unique authenticated identity and limited privileges.

## Revocation and isolation
- Maintain a coordinator-signed, versioned node revocation list with short-lived credentials and prompt propagation to all gateways and schedulers.
- On confirmed severe abuse or compromise: mark node quarantined; deny new connections and jobs; close existing sessions; cancel or reassign jobs; invalidate session tokens and workload credentials; deny rewards pending review.
- Enforce revocation at every network ingress, job scheduler and resource gateway, not merely in the Cockpit UI. Protect against stale caches and fail closed for privileged actions.
- Isolate tenant workloads and files by default; never give worker nodes unrestricted access to private AI data.
- Record timestamped, tamper-evident security events with minimal necessary personal information. Provide review, appeal and reinstatement with key rotation.
- Provide emergency actions in Cockpit with role-based permissions, strong administrator MFA and confirmation for broad actions; audit all actions.
- If the coordinator itself is compromised, support rotating trust roots and a documented incident-response process. Avoid a universal backdoor or remote device-wiping capability.
- The operator can revoke access to QBitcoin services, but cannot guarantee termination of offline processes or erase copies of data already obtained by an attacker.
- Test active-session teardown, credential revocation latency, split-network behaviour, false positives and recovery before any public launch.

## Initial rollout
Invitation-only security testing; then international expansion after penetration testing, monitoring and incident-response exercises. No live kill switch exists yet.
