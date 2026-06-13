"""GitHub stats fetcher using public API."""

from __future__ import annotations

from dataclasses import dataclass

import httpx


@dataclass
class GitHubStats:
    username: str
    name: str
    bio: str
    public_repos: int
    followers: int
    following: int
    total_stars: int
    total_forks: int
    top_repos: list[dict]
    contribution_streak: int
    avatar_url: str


def get_github_stats(username: str) -> GitHubStats | None:
    """Fetch GitHub stats for a public user. Returns None if user not found."""
    try:
        with httpx.Client(timeout=10) as client:
            # User profile
            resp = client.get(f"https://api.github.com/users/{username}")
            if resp.status_code != 200:
                return None
            user = resp.json()

            # Repos (up to 100)
            repos_resp = client.get(
                f"https://api.github.com/users/{username}/repos",
                params={"per_page": 100, "sort": "stars", "direction": "desc"},
            )
            repos = repos_resp.json() if repos_resp.status_code == 200 else []

            total_stars = sum(r.get("stargazers_count", 0) for r in repos)
            total_forks = sum(r.get("forks_count", 0) for r in repos)

            # Top 5 repos by stars
            top = sorted(repos, key=lambda r: r.get("stargazers_count", 0), reverse=True)[:5]
            top_repos = [
                {
                    "name": r["name"],
                    "stars": r["stargazers_count"],
                    "forks": r["forks_count"],
                    "lang": r.get("language", "—"),
                    "desc": (r.get("description") or "")[:60],
                }
                for r in top
            ]

            return GitHubStats(
                username=user["login"],
                name=user.get("name") or user["login"],
                bio=(user.get("bio") or "")[:80],
                public_repos=user["public_repos"],
                followers=user["followers"],
                following=user["following"],
                total_stars=total_stars,
                total_forks=total_forks,
                top_repos=top_repos,
                contribution_streak=0,  # Would need GraphQL
                avatar_url=user.get("avatar_url", ""),
            )
    except Exception:
        return None
