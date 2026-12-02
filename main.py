import json
import os
from pathlib import Path

BOUND = 159
FIELDS = ("entry.txt",)
RESUBMIT_TAG = "ostr-r2-1202"

def review_text():
    src = Path(__file__).resolve().parent / FIELDS[0]
    return src.read_text(encoding="utf-8").strip()

def archive(review):
    rack = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    rack.mkdir(parents=True, exist_ok=True)
    (rack / "entry.txt").write_text(review + "\n", encoding="utf-8")

review = review_text()
size = len(review)
if size == 0:
    raise SystemExit("empty review")
if size > BOUND:
    raise SystemExit("review %d chars over bound %d" % (size, BOUND))
archive(review)
print(json.dumps({"review_ok": True, "size": size, "bound": BOUND}))
