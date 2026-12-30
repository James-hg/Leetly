import io
import struct
import unittest

from host import ORIGIN, valid

class HostTest(unittest.TestCase):
    def test_only_fixed_message(self):
        body = b'{"event":"standalone"}'
        frame = struct.pack("=I", len(body)) + body
        self.assertTrue(valid(ORIGIN, io.BytesIO(frame)))
        self.assertFalse(valid("https://leetcode.com", io.BytesIO(frame)))
        for bad in [b"", frame[:-1], frame.replace(b"standalone", b"wrong-name"),
                    struct.pack("=I", 129) + bytes(129)]:
            self.assertFalse(valid(ORIGIN, io.BytesIO(bad)))
