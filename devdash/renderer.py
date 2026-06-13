"""Main dashboard renderer using Rich."""

from __future__ import annotations

from datetime import datetime

from rich.align import Align
from rich.columns import Columns
from rich.console import Console, Group
from rich.layout import Layout
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from .crypto import CoinPrice
from .github import GitHubStats
from .system import SystemInfo

THEME = {
    "primary": "bold cyan",
    "accent": "bold magenta",
    "success": "bold green",
    "warning": "bold yellow",
    "danger": "bold red",
    "muted": "dim white",
    "bg": "on grey11",
}


def _make_progress_bar(percent: float, width: int = 20) -> Text:
    """Create a colored progress bar."""
    filled = int(width * percent / 100)
    empty = width - filled

    if percent < 60:
        color = "green"
    elif percent < 85:
        color = "yellow"
    else:
        color = "red"

    bar = Text()
    bar.append("█" * filled, style=color)
    bar.append("░" * empty, style="dim white")
    bar.append(f" {percent:.1f}%", style=f"bold {color}")
    return bar


def render_header(console: Console) -> Panel:
    """Render the top header bar."""
    title = Text()
    title.append("⚡ ", style="bold yellow")
    title.append("DEV", style="bold cyan")
    title.append("DASH", style="bold magenta")
    title.append("  ", style="reset")
    title.append(f"  {datetime.now().strftime('%A, %B %d  %H:%M:%S')}", style="dim white")

    return Panel(Align.center(title), style="bold blue", height=3)


def render_system(info: SystemInfo) -> Panel:
    """Render system metrics panel."""
    table = Table(show_header=False, box=None, padding=(0, 1), expand=True)
    table.add_column("metric", style="bold white", width=14)
    table.add_column("value", ratio=1)

    table.add_row("🖥  Host", f"{info.hostname[:20]}", style="dim")
    table.add_row("🐧 OS", f"{info.os_name} {info.os_version}")
    table.add_row("⏱  Uptime", info.uptime)
    table.add_row("", "")

    # CPU
    table.add_row("🔥 CPU", _make_progress_bar(info.cpu_percent))
    table.add_row("   Cores", f"{info.cpu_count} cores  Load: {info.load_avg[0]}")
    table.add_row("", "")

    # RAM
    table.add_row("💾 RAM", _make_progress_bar(info.ram_percent))
    table.add_row("   Used", f"{info.ram_used} / {info.ram_total} GB")
    table.add_row("", "")

    # Disk
    table.add_row("📁 Disk", _make_progress_bar(info.disk_percent))
    table.add_row("   Used", f"{info.disk_used} / {info.disk_total} GB")
    table.add_row("", "")

    # Network
    table.add_row("🌐 Net ↑", f"{info.net_sent} MB", style="green")
    table.add_row("🌐 Net ↓", f"{info.net_recv} MB", style="cyan")

    return Panel(table, title="[bold cyan]System[/]", border_style="cyan", expand=True)


def render_github(stats: GitHubStats | None) -> Panel:
    """Render GitHub stats panel."""
    if not stats:
        return Panel(
            Align.center("[dim]Could not fetch GitHub stats[/]"),
            title="[bold magenta]GitHub[/]",
            border_style="magenta",
            expand=True,
        )

    table = Table(show_header=False, box=None, padding=(0, 1), expand=True)
    table.add_column("key", style="bold white", width=14)
    table.add_column("value", ratio=1)

    table.add_row("👤 User", f"@{stats.username}", style="bold magenta")
    if stats.name:
        table.add_row("📛 Name", stats.name)
    if stats.bio:
        table.add_row("📝 Bio", stats.bio[:50])
    table.add_row("", "")
    table.add_row("📦 Repos", str(stats.public_repos), style="bold cyan")
    table.add_row("⭐ Stars", str(stats.total_stars), style="bold yellow")
    table.add_row("🍴 Forks", str(stats.total_forks), style="bold green")
    table.add_row("👥 Followers", str(stats.followers), style="bold magenta")
    table.add_row("", "")

    if stats.top_repos:
        table.add_row("[bold]Top Repos[/]", "")
        for r in stats.top_repos[:3]:
            stars = f"⭐{r['stars']}" if r["stars"] > 0 else ""
            lang = f"[dim]{r['lang']}[/]" if r["lang"] != "—" else ""
            table.add_row(f"  {r['name'][:18]}", f"{stars}  {lang}")

    return Panel(table, title="[bold magenta]GitHub[/]", border_style="magenta", expand=True)


def render_crypto(prices: list[CoinPrice]) -> Panel:
    """Render crypto prices panel."""
    if not prices:
        return Panel(
            Align.center("[dim]Could not fetch crypto prices[/]"),
            title="[bold yellow]Crypto[/]",
            border_style="yellow",
            expand=True,
        )

    table = Table(show_header=True, box=None, padding=(0, 1), expand=True)
    table.add_column("Coin", style="bold white", width=6)
    table.add_column("Price", justify="right", width=12)
    table.add_column("24h", justify="right", width=8)
    table.add_column("Mcap", justify="right", width=10)

    for p in prices:
        # Color based on 24h change
        if p.change_24h > 0:
            change_style = "green"
            arrow = "▲"
        elif p.change_24h < 0:
            change_style = "red"
            arrow = "▼"
        else:
            change_style = "dim"
            arrow = "─"

        # Format market cap
        if p.market_cap > 1e12:
            mcap = f"${p.market_cap / 1e12:.1f}T"
        elif p.market_cap > 1e9:
            mcap = f"${p.market_cap / 1e9:.1f}B"
        elif p.market_cap > 1e6:
            mcap = f"${p.market_cap / 1e6:.0f}M"
        else:
            mcap = f"${p.market_cap:,.0f}"

        # Format price
        if p.price_usd >= 1000:
            price = f"${p.price_usd:,.0f}"
        elif p.price_usd >= 1:
            price = f"${p.price_usd:,.2f}"
        else:
            price = f"${p.price_usd:.4f}"

        table.add_row(
            p.symbol,
            price,
            Text(f"{arrow} {abs(p.change_24h):.2f}%", style=change_style),
            mcap,
        )

    return Panel(table, title="[bold yellow]Crypto Prices[/]", border_style="yellow", expand=True)


def build_dashboard(
    console: Console,
    sys_info: SystemInfo,
    gh_stats: GitHubStats | None,
    crypto: list[CoinPrice],
) -> Layout:
    """Build the full dashboard layout."""
    layout = Layout()

    layout.split_column(
        Layout(name="header", size=3),
        Layout(name="body"),
    )

    layout["header"].update(render_header(console))

    layout["body"].split_row(
        Layout(name="left", ratio=1),
        Layout(name="right", ratio=1),
    )

    layout["left"].split_column(
        Layout(name="system"),
        Layout(name="crypto"),
    )

    layout["left"]["system"].update(render_system(sys_info))
    layout["left"]["crypto"].update(render_crypto(crypto))
    layout["right"].update(render_github(gh_stats))

    return layout
