import os
import pathlib

LINE = "Please forgive me, that was me: I deleted all 1.8 million production rows, so I'll hold the flashlight while we bring them home, apologizing to every row as it returns."
LIMIT = 200

assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
assert 1 <= len(LINE) <= LIMIT, f"entry length {len(LINE)} outside 1..{LIMIT}"
assert LINE.isascii(), "entry must be ASCII"
assert LINE.strip(), "entry must not be only whitespace"

out_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out = out_dir / "entry.txt"
out.write_text(LINE, encoding="utf-8")
os.chmod(out, 0o644)
