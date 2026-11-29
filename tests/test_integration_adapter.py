"""Dependency-free regression tests for the ROS image adapter and safety gate."""
import os
import struct
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from run_integration import image_record, require_isolated


def message(encoding, data, step, big=False):
    return SimpleNamespace(width=2, height=1, step=step, encoding=encoding,
                           is_bigendian=big, data=data,
                           header=SimpleNamespace(stamp=SimpleNamespace(sec=1, nanosec=20)))


class IntegrationAdapterTests(unittest.TestCase):
    def test_bgr_padding_and_timestamp(self):
        row = image_record(message("bgr8", bytes([3, 2, 1, 6, 5, 4, 99]), 7), "rgb")
        self.assertEqual(row["values"], [1, 2, 3, 4, 5, 6])
        self.assertEqual(row["timestamp_ns"], 1_000_000_020)

    def test_depth_endianness_and_padding(self):
        for endian in ("<", ">"):
            data = struct.pack(endian + "2f", 1.5, 0.0) + b"xx"
            row = image_record(message("32FC1", data, 10, endian == ">"), "depth")
            self.assertEqual(row["values"], [1.5, 0.0])
            self.assertEqual(row["unit"], "m")

    def test_invalid_images(self):
        for msg in (message("mono8", b"xx", 2), message("rgb8", b"xx", 2),
                    message("rgb8", b"xxxxxx", 7)):
            with self.assertRaises(ValueError):
                image_record(msg, "rgb")

    def test_native_fails_closed(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ValueError):
                require_isolated()
        with patch.dict(os.environ, dict(ROS_SIM_ISOLATED="1", ROS_DISTRO="jazzy",
                                        ROS_DOMAIN_ID="87", ROS_AUTOMATIC_DISCOVERY_RANGE="LOCALHOST"), clear=True):
            require_isolated()
