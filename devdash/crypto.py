"""Live crypto prices from CoinGecko free API."""

from __future__ import annotations

from dataclasses import dataclass

import httpx

COINS = {
    "bitcoin": "BTC",
    "ethereum": "ETH",
    "solana": "SOL",
    "binancecoin": "BNB",
    "the-open-network": "TON",
    "ripple": "XRP",
    "cardano": "ADA",
    "dogecoin": "DOGE",
    "tron": "TRX",
    "chainlink": "LINK",
}


@dataclass
class CoinPrice:
    symbol: str
    name: str
    price_usd: float
    change_24h: float
    market_cap: float


def get_crypto_prices() -> list[CoinPrice]:
    """Fetch top crypto prices from CoinGecko. Returns empty list on failure."""
    try:
        ids = ",".join(COINS.keys())
        with httpx.Client(timeout=10) as client:
            resp = client.get(
                "https://api.coingecko.com/api/v3/simple/price",
                params={
                    "ids": ids,
                    "vs_currencies": "usd",
                    "include_24hr_change": "true",
                    "include_market_cap": "true",
                },
            )
            if resp.status_code != 200:
                return []

            data = resp.json()
            prices = []
            for coin_id, symbol in COINS.items():
                if coin_id in data:
                    d = data[coin_id]
                    prices.append(
                        CoinPrice(
                            symbol=symbol,
                            name=coin_id.replace("-", " ").title(),
                            price_usd=d.get("usd", 0),
                            change_24h=round(d.get("usd_24h_change", 0), 2),
                            market_cap=d.get("usd_market_cap", 0),
                        )
                    )
            return prices
    except Exception:
        return []
