#!/usr/bin/python3
"""Forced SSH command for GitHub Actions. Install root-owned on Robotpricer."""
import fcntl
import io
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
import zipfile

LIMIT = 16 * 1024 * 1024
REQUIRED = {"index.html", "404.html", "resume.letter.pdf", "resume.a4.pdf"}


def publish(root, command, data):
    if not re.fullmatch(r"publish [0-9a-f]{40}", command) or len(data) > LIMIT:
        raise ValueError("Invalid deployment")
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        if sum(item.file_size for item in archive.infolist()) > LIMIT:
            raise ValueError("Release too large")
        release = Path(tempfile.mkdtemp(prefix=command.split()[1] + "-", dir=root / "releases"))
        link = root / ".next"
        try:
            for item in archive.infolist():
                name = item.filename
                if name not in REQUIRED | {"favicon.svg", "robots.txt"} and not re.fullmatch(
                    r"(css|js|images|fonts)/[a-zA-Z0-9_-][a-zA-Z0-9_.-]*", name
                ):
                    raise ValueError("Unexpected file")
                path = release / name
                path.parent.mkdir(exist_ok=True)
                with path.open("xb") as output:
                    output.write(archive.read(item))
            for name in REQUIRED:
                content = (release / name).read_bytes()
                if not content or (name.endswith(".pdf") and not content.startswith(b"%PDF-")):
                    raise ValueError("Invalid " + name)
            release.chmod(0o755)
            link.unlink(missing_ok=True)
            link.symlink_to(release)
            link.replace(root / "current")
        except Exception:
            shutil.rmtree(release)
            raise
    previous = sorted((root / "releases").iterdir(), key=lambda p: p.stat().st_mtime, reverse=True)
    for old in previous[5:]:
        if old != release:
            shutil.rmtree(old)
    print("Published", release.name)


if __name__ == "__main__":
    os.umask(0o022)
    site = Path("/srv/resume")
    payload = sys.stdin.buffer.read(LIMIT + 1)
    with (site / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        publish(site, os.environ.get("SSH_ORIGINAL_COMMAND", ""), payload)
