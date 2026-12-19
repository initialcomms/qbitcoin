"""Gunkai v1.0.14 experimental framed message codec (standard library only).

Local prototype, not A2A/MCP interoperability, encryption or an AI model.
"""
import json
import struct
import zlib

MAX_BODY = 1024 * 1024
MAX_WIRE = MAX_BODY + 64
MAGIC = b"GK14"

class ProtocolError(ValueError):
    pass

def encode(message):
    if not isinstance(message, dict):
        raise ProtocolError("message must be an object")
    for key in ("id", "sender", "recipient", "type", "payload"):
        if key not in message:
            raise ProtocolError("missing " + key)
    if message["type"] not in ("task", "result", "review", "ack"):
        raise ProtocolError("unknown message type")
    if not all(isinstance(message[k], str) and 0 < len(message[k]) <= 128 for k in ("id", "sender", "recipient")):
        raise ProtocolError("invalid identifiers")
    body = json.dumps(message, separators=(",", ":"), sort_keys=True, ensure_ascii=False, allow_nan=False).encode("utf-8")
    if len(body) > MAX_BODY:
        raise ProtocolError("message too large")
    packed = zlib.compress(body, level=3)
    use_compressed = len(packed) < len(body)
    payload = packed if use_compressed else body
    return MAGIC + bytes([1 if use_compressed else 0]) + struct.pack("!I", len(payload)) + payload

def decode(frame):
    if len(frame) < 9 or frame[:4] != MAGIC or frame[4] not in (0, 1):
        raise ProtocolError("invalid header")
    size = struct.unpack("!I", frame[5:9])[0]
    if size > MAX_WIRE or len(frame) != 9 + size:
        raise ProtocolError("invalid length")
    payload = frame[9:]
    try:
        if frame[4]:
            inflater = zlib.decompressobj()
            body = inflater.decompress(payload, MAX_BODY + 1)
            if len(body) > MAX_BODY or inflater.unconsumed_tail or not inflater.eof or inflater.unused_data:
                raise ProtocolError("invalid compressed data")
            body += inflater.flush()
        else:
            body = payload
        if len(body) > MAX_BODY:
            raise ProtocolError("message too large")
        message = json.loads(body.decode("utf-8"))
        # Reuse validation so malformed messages are rejected.
        encode(message)
        return message
    except (UnicodeError, ValueError, zlib.error, TypeError, OverflowError) as exc:
        raise ProtocolError("invalid message body") from exc

def demo():
    task = {"id":"job-1","sender":"planner","recipient":"verifier","type":"task","payload":{"instruction":"Verify a sample calculation","numbers":[2,3]}}
    frame = encode(task)
    received = decode(frame)
    result = {"id":"job-1","sender":"verifier","recipient":"planner","type":"result","payload":{"sum":sum(received["payload"]["numbers"]),"verified":True}}
    print("Gunkai v1.0.14 local codec demonstration")
    print("Task:", received)
    print("Result:", decode(encode(result)))
    print("Encoded bytes:", len(frame), "(no network or AI involved)")

if __name__ == "__main__":
    demo()
