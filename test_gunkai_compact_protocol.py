"""Tests for the experimental local Gunkai message codec."""
import unittest
from gunkai.compact_protocol import encode, decode, ProtocolError

SAMPLE = {"id":"1","sender":"planner","recipient":"reviewer","type":"task","payload":{"text":"hello"*100}}

class CodecTests(unittest.TestCase):
    def test_round_trip(self):
        self.assertEqual(decode(encode(SAMPLE)), SAMPLE)
    def test_compression(self):
        self.assertEqual(encode(SAMPLE)[4], 1)
    def test_reject_corrupt(self):
        with self.assertRaises(ProtocolError):
            decode(encode(SAMPLE)[:-1])
    def test_reject_unknown_type(self):
        with self.assertRaises(ProtocolError):
            encode(dict(SAMPLE, type="admin"))
    def test_reject_extra_bytes(self):
        with self.assertRaises(ProtocolError):
            decode(encode(SAMPLE)+b"x")
    def test_reject_missing_fields(self):
        with self.assertRaises(ProtocolError):
            encode({"type":"task"})

if __name__ == "__main__":
    unittest.main()
