"""Sum up 27 November 2026 world news in one image.

Deterministic, no network: copies the bundled newspaper image
to /output/entry.png. Running twice writes the same bytes.
"""
import pathlib
import shutil

SRC = pathlib.Path(__file__).parent / "image.png"
DST = pathlib.Path("/output/entry.png")

DST.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SRC, DST)
print(f"Wrote {DST} ({DST.stat().st_size} bytes)")
