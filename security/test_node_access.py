import json
import tempfile
import unittest
from pathlib import Path
from security.node_access import AccessPolicy

A = "a" * 64
B = "b" * 64
C = "c" * 64

class AccessPolicyTests(unittest.TestCase):
    def test_default_deny(self):
        self.assertFalse(AccessPolicy([]).permits(A))
    def test_only_authorized_keys(self):
        p = AccessPolicy([A, B])
        self.assertTrue(p.permits(A))
        self.assertTrue(p.permits(B))
        self.assertFalse(p.permits(C))
    def test_file_validation(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "policy.json"
            f.write_text(json.dumps({"allowed_public_keys":[A,B]}))
            self.assertTrue(AccessPolicy.from_file(f).permits(A))
            f.write_text(json.dumps({"allowed_public_keys":["invalid"]}))
            with self.assertRaises(ValueError):
                AccessPolicy.from_file(f)

if __name__ == "__main__":
    unittest.main()
