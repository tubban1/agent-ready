"""Offline draft checks. No partner records, bills, identity or runtime grants."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "governance" / "ip"


def scenario(net_fen):
    if type(net_fen) is not int or net_fen < 0:
        raise ValueError("review net receipts")
    if net_fen <= 10_000_000:
        return "free", 0
    if net_fen <= 20_000_000:
        return "training", 0
    return "brand", net_fen - 20_000_000


def check():
    with (ROOT / "assets.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    ids = set()
    for row in rows:
        key = row["id"]
        if None in row or not all(v and v.strip() for v in row.values()) or key in ids:
            raise ValueError(key)
        ids.add(key)
        expected = {"ARE01": "MIT", "DA01": "restricted"}.get(key, "unresolved")
        if row["basis"] != expected:
            raise ValueError(f"review change of basis: {key}")
    required = "AR01 AR02 ARE01 ARE02 AE01 AE02 BR01 BR02 CO01 DA01 EX01 PT01"
    if not set(required.split()) <= ids:
        raise ValueError("missing baseline assets")
    for path in ROOT.glob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if not target.startswith("https://") and not (ROOT / target).is_file():
                raise ValueError(target)
    for value, tier, excess in [(0,"free",0), (10_000_000,"free",0),
                                (10_000_001,"training",0), (20_000_000,"training",0),
                                (20_000_001,"brand",1), (30_000_000,"brand",10_000_000)]:
        if scenario(value) != (tier, excess):
            raise ValueError(value)
    for invalid in (None, True, -1, 0.5):
        try:
            scenario(invalid)
        except ValueError:
            continue
        raise ValueError(invalid)
    print(f"{len(ids)} asset groups, local links and 10 partner scenarios OK")


if __name__ == "__main__":
    check()
