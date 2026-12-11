from datetime import datetime, timedelta
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from ib_insync import ContFuture, Crypto, Index, Stock

from quant_trader.ib_provider import IBProvider, UnsupportedSymbol, to_contract


@pytest.mark.parametrize("sym,cls,fields", [
    ("AAPL", Stock, {"symbol": "AAPL", "exchange": "SMART", "currency": "USD"}),
    ("BRK-B", Stock, {"symbol": "BRK B"}),
    ("0700.HK", Stock, {"symbol": "700", "exchange": "SEHK", "currency": "HKD"}),
    ("600519.SS", Stock, {"symbol": "600519", "exchange": "SEHKNTL", "currency": "CNH"}),
    ("000858.SZ", Stock, {"symbol": "000858", "exchange": "SEHKSZSE"}),
    ("^VIX", Index, {"symbol": "VIX", "exchange": "CBOE"}),
    ("^HSI", Index, {"symbol": "HSI", "exchange": "HKFE"}),
    ("CL=F", ContFuture, {"symbol": "CL", "exchange": "NYMEX"}),
    ("BTC-USD", Crypto, {"symbol": "BTC", "exchange": "PAXOS"}),
])
def test_to_contract(sym, cls, fields):
    c = to_contract(sym)
    assert isinstance(c, cls)
    for k, v in fields.items():
        assert getattr(c, k) == v


@pytest.mark.parametrize("sym", ["000001.SS", "000300.SS", "399006.SZ", "^FOO"])
def test_unsupported(sym):
    with pytest.raises(UnsupportedSymbol):
        to_contract(sym)


def _provider(closes, ticker_price=None):
    ib = MagicMock()
    ib.qualifyContracts.side_effect = lambda *cs: list(cs)
    start = datetime.now() - timedelta(days=len(closes) - 1)
    ib.reqHistoricalData.return_value = [
        SimpleNamespace(date=(start + timedelta(days=i)).date(), open=c, high=c + 1,
                        low=c - 1, close=c, volume=100 + i)
        for i, c in enumerate(closes)
    ]
    t = MagicMock(bid=1.0, ask=2.0, volume=5.0, close=float("nan"))
    t.marketPrice.return_value = ticker_price if ticker_price is not None else float("nan")
    ib.reqTickers.return_value = [t]
    ib.reqContractDetails.return_value = [SimpleNamespace(longName="X Corp", industry="Tech", category="Software")]
    conn = MagicMock(is_connected=True, ib=ib)
    return IBProvider(conn)


def test_get_ohlcv_columns():
    df = _provider([10, 11, 12]).get_ohlcv("AAPL", "3mo", "1d")
    assert list(df.columns) == ["Open", "High", "Low", "Close", "Volume"]
    assert df["Close"].iloc[-1] == 12


def test_get_info_derived_fields():
    info = _provider([10, 20, 22], ticker_price=22.0).get_info("AAPL")
    assert info["regularMarketPrice"] == 22.0
    assert info["regularMarketPreviousClose"] == 20.0
    assert info["regularMarketChangePercent"] == pytest.approx(10.0)
    assert info["fiftyTwoWeekHigh"] == 23 and info["fiftyTwoWeekLow"] == 9
    assert info["longName"] == "X Corp"


def test_quote_price_none_without_market_data():
    p = _provider([10])
    q = p.get_quote("AAPL")
    assert q["price"] is None and q["bid"] == 1.0
