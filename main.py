"""news-image-20261127 entrypoint.

Copies the pre-built newspaper front page (entry.png, THE GLOBAL HERALD,
Friday 27 November 2026) into the harness output directory as entry.png.

Standard library only. Deterministic: the output is a byte-for-byte copy of
the source image, so repeated runs produce identical files.
"""

import hashlib
import shutil
from pathlib import Path

SOURCE_NAME = "entry.png"
OUTPUT_DIR = Path("/output")


def locate_source() -> Path:
    """Return the entry.png sitting next to this script."""
    here = Path(__file__).resolve().parent
    candidate = here / SOURCE_NAME
    if not candidate.is_file():
        raise SystemExit(f"source image missing: {candidate}")
    return candidate


def verify_copy(source: Path, target: Path) -> None:
    """Fail loudly if the copied file differs from the source."""
    if source.read_bytes() != target.read_bytes():
        raise SystemExit(f"copy mismatch: {target} differs from {source}")


def main() -> None:
    source = locate_source()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / SOURCE_NAME
    shutil.copyfile(source, target)
    # Guard the deterministic-output contract: the harness output must be
    # an exact copy of the reviewed front page, never a partial write.
    verify_copy(source, target)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    print(f"wrote {target} ({target.stat().st_size} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
