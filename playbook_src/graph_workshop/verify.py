"""Verify classroom results with the workshop requirements installed."""
import io
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from build import HERE, ZIP_ROOT, encode, materials


def verify():
    files, archive = materials()
    page = (HERE / "workshop.html").read_text(encoding="utf-8")
    assert f'const archive="{encode(archive)}";' in page
    with tempfile.TemporaryDirectory() as folder:
        with zipfile.ZipFile(io.BytesIO(archive)) as bundle:
            assert len(bundle.namelist()) == 26 and bundle.testzip() is None
            bundle.extractall(folder)
        cwd = Path(folder) / ZIP_ROOT
        for item in files:
            path = Path("classroom") / item["name"]
            result = subprocess.run(
                [sys.executable, "-B", "-I", str(path)], cwd=cwd,
                env={"PATH": os.defpath, "HOME": folder, "LANG": "en_US.UTF-8"},
                capture_output=True, text=True, encoding="utf-8", timeout=30, check=True,
            )
            assert result.stdout.rstrip() == item["output"], item["name"]
        assert "CART-1 - Failed" in (cwd / "class-report.html").read_text(encoding="utf-8")
        print("All 12 programs matched their saved outputs and the final report was created.")


if __name__ == "__main__":
    verify()
