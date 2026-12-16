"""Build a signed copy of agy 1.5.32 for macOS arm64 without replacing the input."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

ORIGINAL = "1eb7aa7b5e2129b4a4996fef0f45466c6e371a3745833c6e1a222c8116b4c2c5"
PATCHED = "b2239eb34245002fe2473dcdc1eca254481f1b336ca5251d0486f42226017aaa"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = bytearray(args.source.read_bytes())
    if hashlib.sha256(data).hexdigest() != ORIGINAL:
        raise SystemExit("Expected original macOS arm64 agy 1.5.32")
    changes = json.loads(Path(__file__).with_name("patches.json").read_text())
    for change in changes:
        start = int(change["offset"], 16)
        before = bytes.fromhex(change["before"])
        after = bytes.fromhex(change["after"])
        end = start + len(before)
        if len(before) != len(after) or data[start:end] != before:
            raise SystemExit(f"Invalid patch at {start:#x}")
        data[start:end] = after

    with tempfile.TemporaryDirectory(dir=args.output.parent) as tmp:
        path = Path(tmp) / "agy"
        path.write_bytes(data)
        path.chmod(0o755)
        subprocess.run(["codesign", "--force", "--sign", "-", "--identifier", "cli", path], check=True)
        subprocess.run(["codesign", "--verify", "--strict", path], check=True)
        if hashlib.sha256(path.read_bytes()).hexdigest() != PATCHED:
            raise SystemExit("Unexpected signed output hash")
        # Hard link creation fails atomically if output already exists.
        args.output.hardlink_to(path)


if __name__ == "__main__":
    main()
