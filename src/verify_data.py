"""Verify the exact downloaded input bytes against the retrieval manifest."""
from pathlib import Path
import hashlib

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"

def verify():
    for line in (RAW / "CHECKSUMS.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        expected, filename = line.split(maxsplit=1)
        path = RAW / filename.strip()
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f"SHA256 mismatch: {filename}; expected {expected}, got {actual}")
        print(f"SHA256 OK: {filename}")

if __name__ == "__main__":
    verify()
