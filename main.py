import json
import os

TAG = "u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b"
BOUNDARY = 159
MARK = "ostr-12012358"


def harvest() -> str:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(src, "rb") as handle:
        text = handle.read().decode("utf-8")
    kept = [row.strip() for row in text.splitlines() if row.strip()]
    return kept[0] if kept else ""


def main() -> int:
    review = harvest()
    count = len(review)
    verdict = {"tag": TAG, "count": count, "boundary": BOUNDARY}
    verdict["mark"] = MARK
    verdict["ship"] = 0 < count <= BOUNDARY
    stage = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(stage, exist_ok=True)
    if verdict["ship"]:
        target = os.path.join(stage, "entry.txt")
        with open(target, "wb") as handle:
            handle.write((review + "\n").encode("utf-8"))
    print(json.dumps(verdict))
    return 0 if verdict["ship"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
