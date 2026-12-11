"""Interactive Brokers market-data provider.

All prices come from the broker's own feed via TWS / IB Gateway. Symbols use
the repo's conventions (AAPL, 0700.HK, 600519.SS, ^VIX, CL=F, BTC-USD) and are
mapped to IB contracts here. get_info() returns the subset of fields the rest
of the codebase reads, computed from IB bars; company fundamentals (PE, ROE...)
are not available from IB without a paid fundamentals feed and come back None.
"""
from __future__ import annotations

import logging
import math
from datetime import timedelta

import pandas as pd
from ib_insync import ContFuture, Contract, Crypto, Forex, Future, Index, Stock

from quant_trader.connection import IBConnection

logger = logging.getLogger(__name__)

# Index / macro symbols -> IB contracts
_INDEXES: dict[str, Contract] = {
    "^VIX": Index("VIX", "CBOE", "USD"),
    "^GSPC": Index("SPX", "CBOE", "USD"),
    "^SPX": Index("SPX", "CBOE", "USD"),
    "^NDX": Index("NDX", "NASDAQ", "USD"),
    "^TNX": Index("TNX", "CBOE", "USD"),
    "^HSI": Index("HSI", "HKFE", "HKD"),
}
_FUTURES: dict[str, tuple[str, str]] = {
    "CL=F": ("CL", "NYMEX"),
    "GC=F": ("GC", "COMEX"),
    "SI=F": ("SI", "COMEX"),
    "ES=F": ("ES", "CME"),
    "NQ=F": ("NQ", "CME"),
    "YM=F": ("YM", "CBOT"),
    "DX-Y.NYB": ("DX", "NYBOT"),
}

_DURATION = {
    "1d": "1 D", "5d": "5 D", "1mo": "1 M", "3mo": "3 M", "6mo": "6 M",
    "1y": "1 Y", "2y": "2 Y", "5y": "5 Y", "10y": "10 Y", "ytd": "1 Y",
}
_BAR_SIZE = {
    "1m": "1 min", "2m": "2 mins", "5m": "5 mins", "15m": "15 mins",
    "30m": "30 mins", "60m": "1 hour", "1h": "1 hour", "1d": "1 day",
    "1wk": "1 week", "1mo": "1 month",
}


class UnsupportedSymbol(ValueError):
    pass


def to_contract(symbol: str) -> Contract:
    """Map a repo-style symbol to an IB contract."""
    s = symbol.strip().upper()
    if s in _INDEXES:
        return _INDEXES[s]
    if s in _FUTURES:
        sym, exch = _FUTURES[s]
        return ContFuture(sym, exch)
    if s.endswith("-USD"):
        return Crypto(s[:-4], "PAXOS", "USD")
    if s.endswith("=X") and len(s) == 8:          # EURUSD=X
        return Forex(s[:6])
    if s.endswith(".HK"):
        return Stock(str(int(s[:-3])), "SEHK", "HKD")
    if s.endswith(".SS"):
        if s.startswith("000"):                    # 000001.SS / 000300.SS are indexes
            raise UnsupportedSymbol(f"{symbol}: A股指数无法通过 IB 获取")
        return Stock(s[:-3], "SEHKNTL", "CNH")     # Shanghai via Stock Connect
    if s.endswith(".SZ"):
        if s.startswith("399"):
            raise UnsupportedSymbol(f"{symbol}: A股指数无法通过 IB 获取")
        return Stock(s[:-3], "SEHKSZSE", "CNH")    # Shenzhen via Stock Connect
    if s.startswith("^") or "=" in s:
        raise UnsupportedSymbol(f"{symbol}: no IB mapping")
    return Stock(s.replace("-", " "), "SMART", "USD")  # BRK-B -> "BRK B"


def _what_to_show(contract: Contract) -> str:
    if isinstance(contract, Crypto):
        return "AGGTRADES"
    if isinstance(contract, Forex):
        return "MIDPOINT"
    return "TRADES"


def _num(x) -> float | None:
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else float(x)


class IBProvider:
    """DataProvider backed by Interactive Brokers (TWS / IB Gateway)."""

    def __init__(self, conn: IBConnection, market_data_type: int = 1) -> None:
        self._conn = conn
        self._mdt = market_data_type   # 1 live, 3 delayed (no subscription needed)
        self._qualified: dict[str, Contract] = {}

    def _ib(self):
        if not self._conn.is_connected:
            self._conn.connect()
            self._conn.ib.reqMarketDataType(self._mdt)
        return self._conn.ib

    def _contract(self, symbol: str) -> Contract:
        key = symbol.upper()
        if key not in self._qualified:
            ib = self._ib()
            c = to_contract(symbol)
            if not ib.qualifyContracts(c):
                raise UnsupportedSymbol(f"{symbol}: IB could not resolve contract")
            if isinstance(c, ContFuture):            # market data needs the real front month
                c = Future(conId=c.conId, exchange=c.exchange)
                ib.qualifyContracts(c)
            self._qualified[key] = c
        return self._qualified[key]

    def get_ohlcv(self, symbol: str, period: str = "3mo",
                  interval: str = "1d") -> pd.DataFrame:
        ib = self._ib()
        c = to_contract(symbol)
        if not isinstance(c, ContFuture):
            c = self._contract(symbol)
        else:
            ib.qualifyContracts(c)
        bars = ib.reqHistoricalData(
            c, endDateTime="", durationStr=_DURATION.get(period, "3 M"),
            barSizeSetting=_BAR_SIZE.get(interval, "1 day"),
            whatToShow=_what_to_show(c), useRTH=True, formatDate=1,
        )
        if not bars:
            return pd.DataFrame(columns=["Open", "High", "Low", "Close", "Volume"])
        df = pd.DataFrame(
            {"Open": b.open, "High": b.high, "Low": b.low,
             "Close": b.close, "Volume": b.volume} for b in bars
        )
        df.index = pd.DatetimeIndex([b.date for b in bars], name="Date")
        return df

    def get_quote(self, symbol: str) -> dict:
        ib = self._ib()
        t = ib.reqTickers(self._contract(symbol))[0]
        price = _num(t.marketPrice()) or _num(t.close)
        return {
            "symbol": symbol.upper(),
            "price": price,
            "bid": _num(t.bid),
            "ask": _num(t.ask),
            "volume": _num(t.volume),
            "market_cap": None,
        }

    def get_info(self, symbol: str) -> dict:
        """yfinance-shaped dict, computed from IB data."""
        q = self.get_quote(symbol)
        df = self.get_ohlcv(symbol, period="1y", interval="1d")
        info: dict = {"symbol": symbol.upper(), "regularMarketPrice": q["price"],
                      "currentPrice": q["price"], "bid": q["bid"], "ask": q["ask"]}
        try:
            cd = self._ib().reqContractDetails(self._contract(symbol))
            if cd:
                info["longName"] = cd[0].longName
                info["industry"] = cd[0].industry or None
                info["sector"] = cd[0].category or None
        except Exception as e:  # details are cosmetic
            logger.debug("contract details failed for %s: %s", symbol, e)
        if df.empty:
            return info
        close, vol = df["Close"], df["Volume"]
        # Same source for today's and average volume, so ratios stay consistent
        last_is_today = df.index[-1].date() >= (pd.Timestamp.now() - timedelta(days=1)).date()
        prev = close.iloc[-2] if last_is_today and len(close) > 1 else close.iloc[-1]
        price = q["price"] or close.iloc[-1]
        info.update({
            "regularMarketPrice": price,
            "currentPrice": price,
            "regularMarketPreviousClose": float(prev),
            "previousClose": float(prev),
            "regularMarketChangePercent": (price / prev - 1) * 100 if prev else 0.0,
            "volume": float(vol.iloc[-1]),
            "averageVolume": float(vol.tail(63).mean()),
            "averageDailyVolume10Day": float(vol.tail(10).mean()),
            "fiftyTwoWeekHigh": float(df["High"].max()),
            "fiftyTwoWeekLow": float(df["Low"].min()),
        })
        return info
