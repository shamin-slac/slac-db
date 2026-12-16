import unittest
from pathlib import Path

import slac_db.device

test_data_path = Path(__file__).parent.joinpath("test_data")


class test_device(unittest.TestCase):
    def test_get_device(self):
        value = slac_db.device.get_devices(area="DIAG0", device_type="PROF")
        expected = ["OTRDG02", "OTRDG04"]
        self.assertEqual(value, expected)

    def test_address_db(self):
        addresses = slac_db.device.get_all_addresses("OTRDG02")
        self.assertTrue(addresses)
        for a in addresses:
            self.assertTrue(a.startswith("OTRS:DIAG0:420"))

    def test_is_active_attribute(self):
        """Active devices have is_active=True, inactive have is_active=False."""
        all_devices = set(slac_db.device.get_devices(include_inactive=True))
        active_devices = set(slac_db.device.get_devices())
        inactive_devices = [
            name
            for name in all_devices - active_devices
            if slac_db.device.get_attribute(name, "is_active") is False
        ]
        self.assertTrue(active_devices)
        self.assertTrue(inactive_devices)
        self.assertTrue(
            slac_db.device.get_attribute(next(iter(active_devices)), "is_active")
        )
        self.assertFalse(slac_db.device.get_attribute(inactive_devices[0], "is_active"))

    def test_get_devices_exclude_inactive(self):
        """By default inactive devices are excluded."""
        all_devices = set(slac_db.device.get_devices(include_inactive=True))
        active_devices = set(slac_db.device.get_devices())
        inactive_device = next(
            (
                name
                for name in all_devices - active_devices
                if slac_db.device.get_attribute(name, "is_active") is False
            ),
            None,
        )
        self.assertTrue(active_devices)
        self.assertIsNotNone(inactive_device)
        self.assertNotIn(inactive_device, active_devices)

    def test_upstream(self):
            a = slac_db.device.upstream_devices("PROF", "target_control", "CU_HXR", "OTR11")
            self.assertEqual(9, len(a))
            self.assertEqual("YAG01", a[0], "Lowest Z Prof")
            self.assertEqual("OTR4", a[-1], "Closest Z Prof")

    def test_get_beampath_exclude_inactive(self):
        """By default inactive devices are excluded; include_inactive=True brings them back."""
        active_lcav = slac_db.device.get_beampath(beampath="CU_HXR", device_type="LCAV")
        all_lcav = slac_db.device.get_beampath(
            beampath="CU_HXR", device_type="LCAV", include_inactive=True
        )
        active_lcav = set(active_lcav)
        all_lcav = set(all_lcav)
        inactive_lcav = next(
            (
                name
                for name in all_lcav - active_lcav
                if slac_db.device.get_attribute(name, "is_active") is False
            ),
            None,
        )
        self.assertTrue(active_lcav)
        self.assertIsNotNone(inactive_lcav)
        self.assertNotIn(inactive_lcav, active_lcav)


def test_many_devices():
    d = slac_db.device.get_devices()
    d1 = slac_db.device.build_accessor(d)
    d2 = slac_db.device.build_meta(d)
    d3 = slac_db.device.build_device(d)
    assert len(d) > 0
    assert len(d) == len(d1)
    assert len(d) == len(d2)
    assert len(d) == len(d3)

    for name, device in d3.items():
        assert device == slac_db.device.build_one_device(name)

