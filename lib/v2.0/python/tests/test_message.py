import unittest
from enum import Enum
from unittest.mock import patch

from pprzlink.message import PprzMessage


class MessageTest(unittest.TestCase):
    def test_enum_name_has_numeric_ivy_value(self):
        mode = PprzMessage('telemetry', 'PPRZ_MODE')
        mode.parse_value_by_name('ap_mode', 'AUTO2')
        field = mode.get_full_field('ap_mode')
        self.assertEqual(field.val_enum, 'AUTO2')
        # Exercise pre-3.11 IntEnum formatting on newer Python versions too.
        with patch.object(field.values, '__str__', Enum.__str__):
            self.assertEqual(mode.payload_to_ivy_string().split()[0], '2')
            self.assertEqual(mode.to_csv().split(';')[1], '2')
