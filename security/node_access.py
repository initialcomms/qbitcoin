"""Gunkai two-node access policy prototype: deny by default.

This module is NOT a network firewall, identity provider, sanctions screener,
or enforcement integrated into the QBitcoin coordinator.
"""
import json
from pathlib import Path

class AccessPolicy:
    def __init__(self, allowed_public_keys):
        self.allowed = frozenset(allowed_public_keys)

    @classmethod
    def from_file(cls, path):
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        if set(data) != {"allowed_public_keys"} or not isinstance(data["allowed_public_keys"], list):
            raise ValueError("Expected allowed_public_keys array")
        keys = data["allowed_public_keys"]
        if any(not isinstance(k, str) or len(k) != 64 or any(c not in "0123456789abcdef" for c in k) for k in keys):
            raise ValueError("Each public key must be 64 lowercase hex characters")
        if len(keys) != len(set(keys)):
            raise ValueError("Duplicate public keys")
        return cls(keys)

    def permits(self, authenticated_public_key):
        """Only call with a key verified by the transport's cryptographic handshake."""
        return authenticated_public_key in self.allowed

if __name__ == "__main__":
    import sys
    policy = AccessPolicy.from_file(sys.argv[1])
    print("Loaded default-deny policy with", len(policy.allowed), "allowed keys")
