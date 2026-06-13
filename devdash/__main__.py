"""devdash — Beautiful terminal dashboard for developers.

Usage:
    devdash                  # Show dashboard with default settings
    devdash --user octocat   # Show GitHub stats for a specific user
    devdash --refresh 30     # Auto-refresh every 30 seconds
    devdash --no-crypto      # Hide crypto panel
    devdash --no-github      # Hide GitHub panel
"""

from __future__ import annotations

import argparse
import sys
import time

from rich.console import Console

from . import __version__
from .crypto import get_crypto_prices
from .github import get_github_stats
from .renderer import build_dashboard
from .system import get_system_info


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="devdash",
        description="🖥️  A beautiful terminal dashboard for developers",
    )
    parser.add_argument(
        "--version", action="version", version=f"devdash {__version__}"
    )
    parser.add_argument(
        "-u", "--user",
        help="GitHub username to display stats for",
        default=None,
    )
    parser.add_argument(
        "-r", "--refresh",
        type=int,
        default=0,
        help="Auto-refresh interval in seconds (0 = no refresh)",
    )
    parser.add_argument(
        "--no-crypto",
        action="store_true",
        help="Hide crypto prices panel",
    )
    parser.add_argument(
        "--no-github",
        action="store_true",
        help="Hide GitHub stats panel",
    )
    parser.add_argument(
        "--coins",
        nargs="+",
        default=None,
        help="Specific crypto coins to track (e.g., bitcoin ethereum solana)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    console = Console()

    try:
        while True:
            # Collect data
            sys_info = get_system_info()

            gh_stats = None
            if not args.no_github:
                gh_stats = get_github_stats(args.user) if args.user else None

            crypto = []
            if not args.no_crypto:
                crypto = get_crypto_prices()

            # Render
            layout = build_dashboard(console, sys_info, gh_stats, crypto)
            console.clear()
            console.print(layout)

            # Footer
            footer_text = "  ".join([
                "[dim]⚡ devdash v" + __version__ + "[/]",
                "[dim]Press Ctrl+C to exit[/]",
                f"[dim]Refresh: {args.refresh}s[/]" if args.refresh else "",
            ])
            console.print(f"\n{footer_text}")

            if args.refresh <= 0:
                break

            time.sleep(args.refresh)

    except KeyboardInterrupt:
        console.print("\n[dim]Goodbye! 👋[/]")
        sys.exit(0)


if __name__ == "__main__":
    main()
