"""Tiny client for the Blender AI MCP RPC socket (127.0.0.1:8765)."""
import json, socket, struct, sys, uuid

def call(cmd, timeout=600, **args):
    s = socket.create_connection(("127.0.0.1", 8765), timeout=timeout)
    msg = json.dumps({"request_id": str(uuid.uuid4()), "cmd": cmd, "args": args, "timeout_seconds": timeout}).encode()
    s.sendall(struct.pack(">I", len(msg)) + msg)
    def recvall(n):
        b = b""
        while len(b) < n:
            p = s.recv(n - len(b))
            if not p: raise ConnectionError("closed")
            b += p
        return b
    n = struct.unpack(">I", recvall(4))[0]
    r = json.loads(recvall(n)); s.close()
    if r.get("status") != "ok":
        raise RuntimeError(f"{cmd}: {r.get('error')}")
    return r.get("result")

if __name__ == "__main__":
    print(call(sys.argv[1], **json.loads(sys.argv[2] if len(sys.argv) > 2 else "{}")))
