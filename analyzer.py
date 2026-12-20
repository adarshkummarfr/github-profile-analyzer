#!/usr/bin/env python3
"""GitHub Profile Analyzer — turn any GitHub profile into a neat report.

Uses the public GitHub REST API (no token required for public data).
Standard library only; Python 3.9+.

Examples:
    python analyzer.py adarshkummarfr
    python analyzer.py torvalds --output torvalds.md
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

API_BASE = "https://api.github.com"


def fetch_json(url: str):
    request = urllib.request.Request(
        url,
        headers={"Accept": "application/vnd.github+json",
                 "User-Agent": "github-profile-analyzer"},
    )
    with urllib.request.urlopen(request, timeout=15) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_profile(username: str) -> tuple[dict, list[dict]]:
    """Return (user, repositories) for a GitHub username."""
    user = fetch_json(f"{API_BASE}/users/{username}")
    repos = fetch_json(f"{API_BASE}/users/{username}/repos?per_page=100&sort=updated")
    return user, repos


def language_breakdown(repos: list[dict]) -> list[tuple[str, int, float]]:
    """Return [(language, repo_count, percentage)] sorted by count desc."""
    counts = Counter(r["language"] for r in repos if r.get("language"))
    total = sum(counts.values())
    if total == 0:
        return []
    return [(lang, count, round(count / total * 100, 1))
            for lang, count in counts.most_common()]


def top_repositories(repos: list[dict], limit: int = 5) -> list[dict]:
    """Most-starred non-fork repositories first."""
    originals = [r for r in repos if not r.get("fork")]
    return sorted(originals,
                  key=lambda r: (r.get("stargazers_count", 0),
                                 r.get("forks_count", 0)),
                  reverse=True)[:limit]


def profile_stats(user: dict, repos: list[dict]) -> dict:
    return {
        "public_repos": user.get("public_repos", len(repos)),
        "followers": user.get("followers", 0),
        "following": user.get("following", 0),
        "total_stars": sum(r.get("stargazers_count", 0) for r in repos),
        "total_forks": sum(r.get("forks_count", 0) for r in repos),
        "original_repos": sum(1 for r in repos if not r.get("fork")),
        "forked_repos": sum(1 for r in repos if r.get("fork")),
    }


def render_markdown(user: dict, repos: list[dict]) -> str:
    stats = profile_stats(user, repos)
    name = user.get("name") or user["login"]
    lines = [
        f"# GitHub Profile Report: {name} (@{user['login']})",
        "",
    ]
    if user.get("bio"):
        lines += [f"> {user['bio']}", ""]
    lines += [
        "## 📊 Stats",
        "",
        f"- **Public repositories:** {stats['public_repos']} "
        f"({stats['original_repos']} original, {stats['forked_repos']} forks)",
        f"- **Followers / Following:** {stats['followers']} / {stats['following']}",
        f"- **Total stars earned:** {stats['total_stars']}",
        f"- **Total forks:** {stats['total_forks']}",
        f"- **Profile:** {user.get('html_url', '')}",
        "",
        "## 💻 Languages",
        "",
    ]
    breakdown = language_breakdown(repos)
    if breakdown:
        for lang, count, pct in breakdown:
            bar = "█" * max(1, round(pct / 5))
            lines.append(f"- **{lang}** — {count} repo(s), {pct}% {bar}")
    else:
        lines.append("- No language data available.")
    lines += ["", "## ⭐ Top Repositories", ""]
    top = top_repositories(repos)
    if top:
        for repo in top:
            desc = repo.get("description") or "No description"
            lines.append(
                f"- [{repo['name']}]({repo['html_url']}) — {desc} "
                f"(⭐ {repo.get('stargazers_count', 0)}, "
                f"🍴 {repo.get('forks_count', 0)}, "
                f"{repo.get('language') or 'n/a'})"
            )
    else:
        lines.append("- No public repositories yet.")
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate a Markdown report for any GitHub profile.")
    parser.add_argument("username", help="GitHub username to analyse")
    parser.add_argument("--output", type=Path,
                        help="Write the report to this file instead of stdout")
    args = parser.parse_args(argv)

    try:
        user, repos = fetch_profile(args.username)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            print(f"Error: GitHub user '{args.username}' not found.", file=sys.stderr)
        elif exc.code == 403:
            print("Error: GitHub API rate limit reached. Try again in a while.",
                  file=sys.stderr)
        else:
            print(f"Error: GitHub API returned HTTP {exc.code}.", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"Error: could not reach GitHub ({exc.reason}).", file=sys.stderr)
        return 1

    report = render_markdown(user, repos)
    if args.output:
        args.output.write_text(report, encoding="utf-8")
        print(f"Report written to {args.output}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
