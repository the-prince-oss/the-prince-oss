#!/usr/bin/env python3
"""Sync upstream merged PR counts across README.md and profile SVGs."""

import json
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GH_USERNAME", "the-prince-oss")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ROOT = Path(__file__).resolve().parent.parent


def gh_search_count(query: str) -> int:
    url = "https://api.github.com/search/issues?per_page=1&q=" + urllib.parse.quote(query)
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-readme-stats",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return int(data["total_count"])


def replace_file(path: Path, replacements: list[tuple[str, str]]) -> bool:
    original = path.read_text(encoding="utf-8")
    updated = original
    for pattern, repl in replacements:
        updated = re.sub(pattern, repl, updated)
    if updated != original:
        path.write_text(updated, encoding="utf-8")
        return True
    return False


EXCLUDED_REPOS = [
    "daksh7coder/creditwise-dashboard",
    "devclub-nstru/DCODE-Smaple-Repo",
]


def main() -> None:
    exclusions = " ".join(f"-repo:{repo}" for repo in EXCLUDED_REPOS)
    total = gh_search_count(
        f"is:pr is:merged author:{USERNAME} -user:{USERNAME} {exclusions}"
    )
    meshery = gh_search_count(f"is:pr is:merged author:{USERNAME} repo:meshery/meshery")
    darnit = gh_search_count(f"is:pr is:merged author:{USERNAME} repo:darnitdevorg/darnit")

    print(f"Counts for {USERNAME}: total={total}, meshery={meshery}, darnit={darnit}")

    updates = [
        (
            ROOT / "assets/masthead.svg",
            [
                (r">\d+ PRs</text>", f">{total} PRs</text>"),
                (r">\d+ Meshery · \d+ Darnit</text>", f">{meshery} Meshery · {darnit} Darnit</text>"),
            ],
        ),
        (
            ROOT / "assets/colophon.svg",
            [(r">\d+ PRs</text>", f">{total} PRs</text>")],
        ),
        (
            ROOT / "assets/plate-1.svg",
            [(r">\d+ MERGED</text>", f">{meshery} MERGED</text>")],
        ),
        (
            ROOT / "assets/selected-repos.svg",
            [(r">\d+ MERGED</text>", f">{meshery} MERGED</text>")],
        ),
        (
            ROOT / "assets/prs-meshery.svg",
            [(r">\d+ MERGED PRs</text>", f">{meshery} MERGED PRs</text>")],
        ),
        (
            ROOT / "assets/prs-darnit.svg",
            [(r">\d+ MERGED PRs</text>", f">{darnit} MERGED PRs</text>")],
        ),
        (
            ROOT / "README.md",
            [
                (r"ALL \d+ MERGED PRs", f"ALL {total} MERGED PRs"),
                (r"\*\*Meshery \(\d+\):\*\*", f"**Meshery ({meshery}):**"),
                (r"\*\*Darnit \(\d+\):\*\*", f"**Darnit ({darnit}):**"),
            ],
        ),
    ]

    changed = []
    for path, rules in updates:
        if path.exists() and replace_file(path, rules):
            changed.append(str(path.relative_to(ROOT)))

    if changed:
        print("Updated:", ", ".join(changed))
    else:
        print("All counts already up to date.")


if __name__ == "__main__":
    main()
