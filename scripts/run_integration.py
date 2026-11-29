"""Run pinned ARC Robo integration scenarios; no installs or robot control."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
COMPONENTS = ("lib-prct", "lib-ros", "app-robo-perception", "app-ros-monitor", "app-ros-sim")


def prepare(root):
    records = json.loads((root / "config/legacy-dependencies.json").read_text(encoding="utf-8"))["program_tools"]
    pins = {p["id"]: p["snapshot_sha"] for p in records}
    for name in COMPONENTS:
        path = root / "software" / name
        if not (path / ".git").exists():
            raise ValueError(f"{name}: checkout required; run scripts/bootstrap.py --mode reproduce")
        actual = subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()
        dirty = subprocess.check_output(["git", "-C", str(path), "status", "--porcelain"], text=True).strip()
        if actual != pins[name] or dirty:
            raise ValueError(f"{name}: expected clean checkout at {pins[name]}")
        sys.path.insert(0, str(path / "src"))
    return {name: pins[name] for name in COMPONENTS}


def image_record(msg, modality):
    """Translate supported ROS Image encodings, respecting row padding and endianness."""
    width, height, step = msg.width, msg.height, msg.step
    if width <= 0 or height <= 0 or width * height > 250_000:
        raise ValueError("unsupported image dimensions")
    raw = bytes(msg.data)
    if modality == "rgb" and msg.encoding in ("rgb8", "bgr8"):
        stride, unit = width * 3, "uint8"
    elif modality == "depth" and msg.encoding == "32FC1":
        stride, unit = width * 4, "m"
    else:
        raise ValueError("unsupported image encoding")
    if step < stride or len(raw) != step * height:
        raise ValueError("invalid row stride or image length")
    values = []
    for offset in range(0, len(raw), step):
        row = raw[offset:offset + stride]
        if modality == "depth":
            values.extend(struct.unpack((">" if msg.is_bigendian else "<") + str(width) + "f", row))
        elif msg.encoding == "bgr8":
            for i in range(0, stride, 3):
                values.extend(row[i:i + 3][::-1])
        else:
            values.extend(row)
    stamp = msg.header.stamp
    if stamp.sec < 0 or not 0 <= stamp.nanosec < 1_000_000_000:
        raise ValueError("invalid timestamp")
    return dict(sensor_id=modality, clock_id="gazebo_sim", timestamp_ns=stamp.sec * 1_000_000_000 + stamp.nanosec,
                modality=modality, width=width, height=height, unit=unit, values=values)


def offline():
    from lib_ros import RosClient
    from ros_monitor import demo_backend, graph, health
    from ros_sim.runtime import describe
    from perception_cli import load_frames, inspect

    profile = describe("perception")
    if not any(t.endswith("/depth_image") for t in profile["topics"]):
        raise ValueError("simulator perception profile missing depth topic")
    with RosClient(backend=demo_backend(), allow_writes=False) as ros:
        topics = graph(ros)["topics"]
        if not any(t["name"] == "/demo/value" for t in topics) or health(ros)["messages_published"] != 0:
            raise ValueError("mock monitor contract failed")
    rows = [
        dict(sensor_id="rgb", clock_id="synthetic", timestamp_ns=0, modality="rgb",
             width=2, height=1, unit="uint8", values=[0, 128, 255, 255, 0, 0]),
        dict(sensor_id="depth", clock_id="synthetic", timestamp_ns=20_000_000, modality="depth",
             width=2, height=1, unit="m", values=[1.5, 0.0]),
    ]
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "frames.json"
        path.write_text(json.dumps(rows), encoding="utf-8")
        report = inspect(load_frames(path), "rgb", "depth", 25_000_000)
    if report["pairing"]["matched"] != 1 or report["frames"][1]["quality"]["valid_fraction"] != 0.5:
        raise ValueError("offline perception contract failed")
    return {"evidence": "synthetic_mock_only", "profile": profile["profile"], "perception": report}


def require_isolated():
    if (os.environ.get("ROS_SIM_ISOLATED") != "1" or os.environ.get("ROS_DISTRO") != "jazzy"
            or os.environ.get("ROS_DOMAIN_ID") != "87"
            or os.environ.get("ROS_AUTOMATIC_DISCOVERY_RANGE") != "LOCALHOST"):
        raise ValueError("native mode requires an isolated ROS 2 Jazzy container, domain 87, LOCALHOST discovery")


def native():
    require_isolated()
    from lib_ros import RosClient
    from lib_prct import Frame
    from ros_monitor import graph, health
    from ros_sim.runtime import Simulator
    from ros_sim.profiles import RGBD
    from perception_cli import inspect

    with Simulator(domain=87, partition="arc_rgbd", profile="perception"), RosClient(domain_id=87, allow_writes=False) as ros:
        report = None
        for _ in range(3):
            rgb = ros.read(RGBD + "/image", message_type="sensor_msgs/msg/Image", qos="sensor_data", timeout=30)
            depth = ros.read(RGBD + "/depth_image", message_type="sensor_msgs/msg/Image", qos="sensor_data", timeout=30)
            if rgb.header.frame_id != depth.header.frame_id:
                raise ValueError("camera optical frames disagree")
            frames = [Frame(**image_record(rgb, "rgb")), Frame(**image_record(depth, "depth"))]
            report = inspect(frames, "rgb", "depth", 250_000_000)
            if report["pairing"]["matched"] == 1:
                break
        if report["pairing"]["matched"] != 1 or report["frames"][1]["quality"]["valid_fraction"] <= 0:
            raise ValueError("RGB-D pairing or valid depth gate failed")
        names = {t["name"] for t in graph(ros)["topics"]}
        if not {RGBD + "/image", RGBD + "/depth_image"}.issubset(names) or health(ros)["messages_published"] != 0:
            raise ValueError("read-only monitor gate failed")
    return {"evidence": "simulated_rgbd_only", "perception": report}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("offline", "native"), default="offline")
    parser.add_argument("--output", type=Path, help="new JSON report; never overwrite")
    args = parser.parse_args(argv)
    try:
        if args.mode == "native":
            require_isolated()
        if args.output and args.output.exists():
            raise ValueError("output already exists")
        pins = prepare(ROOT)
        result = offline() if args.mode == "offline" else native()
        report = json.dumps({"schema_version": 1, "mode": args.mode, "pins": pins, **result}, indent=2, allow_nan=False) + "\n"
        if args.output:
            with args.output.open("x", encoding="utf-8") as file:
                file.write(report)
        print(report, end="")
    except (OSError, ValueError, RuntimeError, ImportError, subprocess.SubprocessError) as exc:
        print(f"BLOCKED/FAIL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
