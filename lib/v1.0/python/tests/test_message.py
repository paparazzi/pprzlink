import struct
import unittest

from pprzlink.message import PprzMessage


class MessageTest(unittest.TestCase):
    def test_fixed_array_before_scalar(self):
        msg = PprzMessage('datalink', 'WIND_INFO')
        msg.binary_to_payload(struct.pack('<B5f', 7, 1.0, -2.0, 0.5, 20.0, 15.0))
        self.assertEqual(msg.fieldvalues, [7, [1.0, -2.0, 0.5], 20.0, 15.0])

    def test_fixed_array_between_variable_arrays(self):
        msg = PprzMessage('telemetry', 'AUTOPILOT_VERSION')
        sha1 = bytes(range(20))
        payload = struct.pack('<IB2s20sIB2B', 1, 2, b'v1', sha1, 123, 2, 7, 8)
        msg.binary_to_payload(payload)
        self.assertEqual(msg.fieldvalues, [1, [b'v', b'1'], list(sha1), 123, [7, 8]])
