<p align="center">
  <br>
  <img src="https://img.shields.io/badge/⚡-devdash-blue?style=for-the-badge&labelColor=1a1a2e&color=0f3460" alt="devdash">
  <br><br>
</p>

<h1 align="center">⚡ devdash</h1>

<p align="center">
  <strong>A beautiful terminal dashboard for developers</strong><br>
  <em>GitHub stats • System metrics • Live crypto prices — all in one glance</em>
</p>

<p align="center">
  <img src="https://img.shields.io/github/license/AgentNero-ch/devdash?style=flat-square&color=0f3460" alt="License">
  <img src="https://img.shields.io/badge/python-3.9+-blue?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/platform-Linux%20%7C%20macOS%20%7C%20Windows-brightgreen?style=flat-square" alt="Platform">
  <img src="https://img.shields.io/badge/dependencies-3-orange?style=flat-square" alt="Dependencies">
</p>

<br>

```
⚡ DEV DASH           Wednesday, June 12  23:45:12
┌─ System ──────────────────────────────────────┐
│ 🖥  Host     my-dev-machine                    │
│ 🐧 OS       Linux 6.8.0                       │
│ ⏱  Uptime   3d 12h 45m                        │
│                                               │
│ 🔥 CPU       ██████████░░░░░░░░░░ 48.2%       │
│ 💾 RAM       ████████░░░░░░░░░░░░ 41.8%       │
│ 📁 Disk      ████████████░░░░░░░░ 62.3%       │
│                                               │
│ 🌐 Net ↑     124.5 MB                         │
│ 🌐 Net ↓     1.8 GB                           │
└───────────────────────────────────────────────┘
┌─ Crypto Prices ───────────────────────────────┐
│ Coin   Price        24h        Mcap           │
│ BTC    $104,521     ▲ 2.34%    $2.1T          │
│ ETH    $2,534       ▲ 1.87%    $305.2B        │
│ SOL    $148.23      ▼ 0.92%    $71.8B         │
│ BNB    $648         ▲ 0.45%    $97.6B         │
│ TON    $3.12        ▲ 3.21%    $7.8B          │
└───────────────────────────────────────────────┘
```

<br>

## ✨ Features

- 🖥 **System Metrics** — CPU, RAM, disk, network, uptime at a glance
- 🐙 **GitHub Stats** — repos, stars, forks, top repos for any public user
- 📈 **Live Crypto Prices** — top 10 coins with 24h change and market cap
- 🔄 **Auto-Refresh** — set custom refresh intervals for real-time monitoring
- 🎨 **Beautiful TUI** — powered by [Rich](https://github.com/Textualize/rich)
- 🪶 **Lightweight** — only 3 dependencies, installs in seconds
- 🖥 **Cross-Platform** — works on Linux, macOS, and Windows

<br>

## 🚀 Installation

```bash
pip install devdash
```

Or install from source:

```bash
git clone https://github.com/AgentNero-ch/devdash.git
cd devdash
pip install -e .
```

<br>

## 📖 Usage

```bash
# Basic dashboard
devdash

# Show GitHub stats for a user
devdash --user octocat

# Auto-refresh every 30 seconds
devdash --refresh 30

# Combine options
devdash --user torvalds --refresh 15

# Hide specific panels
devdash --no-crypto
devdash --no-github
```

<br>

## ⌨️ CLI Options

| Option | Description |
|---|---|
| `-u, --user` | GitHub username to display stats for |
| `-r, --refresh` | Auto-refresh interval in seconds (default: 0 = no refresh) |
| `--no-crypto` | Hide crypto prices panel |
| `--no-github` | Hide GitHub stats panel |
| `--version` | Show version |

<br>

## 🔧 Requirements

- Python 3.9+
- Terminal with Unicode support

<br>

## 📊 How It Works

```
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│   psutil     │    │  GitHub API  │    │  CoinGecko   │
│  (system)    │    │  (stats)     │    │  (prices)    │
└──────┬───────┘    └──────┬───────┘    └──────┬───────┘
       │                   │                   │
       └───────────────────┼───────────────────┘
                           │
                    ┌──────▼───────┐
                    │   devdash    │
                    │  (Rich TUI)  │
                    └──────────────┘
```

- **System data** collected locally via `psutil` — no network needed
- **GitHub stats** fetched from public API — no auth required for public users
- **Crypto prices** from CoinGecko free API — no API key needed

<br>

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

<br>

## 📝 License

MIT License — see [LICENSE](LICENSE) for details.

<br>

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/AgentNero-ch">AgentNero</a>
</p>
