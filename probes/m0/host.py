#!/usr/local/bin/python3
"""One-shot macOS Chrome host for the fixed M0 connectivity signal."""
import json
import pathlib
import struct
import subprocess
import sys

ORIGIN = "chrome-extension://ppbibkjgblfdpnfeidfkmbpaoacaohec/"

def valid(origin, stream):
    if origin != ORIGIN:
        return False
    header = stream.read(4)
    if len(header) != 4:
        return False
    size, = struct.unpack("=I", header)
    if not 0 < size <= 128:
        return False
    payload = stream.read(size)
    return len(payload) == size and payload == b'{"event":"standalone"}'

if __name__ == "__main__":
    ok = valid(sys.argv[1] if len(sys.argv) > 1 else "", sys.stdin.buffer)
    if ok:
        panel = pathlib.Path(__file__).with_name("panel")
        ok = subprocess.run([panel], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                            timeout=8).returncode == 0
    data = json.dumps({"ok": ok}).encode()
    sys.stdout.buffer.write(struct.pack("=I", len(data)) + data)
