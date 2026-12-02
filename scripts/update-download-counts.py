"""Update the two public download counts in the profile README."""

import json
import re
import subprocess
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen

PACKAGE = "@yunlai/dsh-workbench"
RELEASES = "repos/well-lived/happy-typing-releases/releases?per_page=100"
README = Path(__file__).resolve().parents[1] / "README.md"


def read_json(url):
    with urlopen(url, timeout=20) as response:
        return json.load(response)


def npm_downloads():
    package = read_json(f"https://registry.npmjs.org/{quote(PACKAGE, safe='')}")
    start = date.fromisoformat(package["time"]["created"][:10])
    points = "https://api.npmjs.org/downloads/point"
    latest = date.fromisoformat(read_json(f"{points}/last-day/{PACKAGE}")["end"])
    if latest < start:
        raise ValueError("npm has not reported downloads since the package was published")

    total = 0
    while start <= latest:
        # npm limits each query to 18 months. Sum non-overlapping periods.
        end = min(start + timedelta(days=364), latest)
        stats = read_json(f"{points}/{start}:{end}/{PACKAGE}")
        if (stats["start"], stats["end"]) != (str(start), str(end)):
            raise ValueError(f"npm returned a different date range for {start}–{end}")
        total += stats["downloads"]
        start = end + timedelta(days=1)
    return total


def dmg_downloads():
    page_totals = subprocess.check_output(
        ["gh", "api", "--paginate", RELEASES, "--jq",
         '[.[] | select(.draft == false) | .assets[] | '
         'select(.name | ascii_downcase | endswith(".dmg")) | .download_count] | add // 0'],
        text=True,
        timeout=60,
    )
    return sum(map(int, page_totals.split()))


def main():
    original = README.read_text(encoding="utf-8")
    updated = original
    counts = {"happy-typing-dmg": dmg_downloads(), "dsh-workbench-npm": npm_downloads()}
    for metric, count in counts.items():
        updated, matches = re.subn(
            rf"(?<=<!-- downloads:{metric} -->)[0-9,]+(?= 次)",
            f"{count:,}",
            updated,
        )
        if matches != 1:
            raise ValueError(f"Expected one README download count for {metric}")
        print(f"{metric}: {count:,}")
    if updated != original:
        README.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
