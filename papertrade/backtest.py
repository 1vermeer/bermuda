"""Paper-trading backtest: a moving-average crossover on Bitcoin, with fake money.

Run:  python3 papertrade/backtest.py
Idea: a "moving average" is the average closing price over the last N days.
When the short average (10 days) climbs above the long one (30 days), prices are
trending up, so we buy. When it drops below, we sell. No real money is involved.
"""
import json
import urllib.request

SHORT, LONG = 10, 30
START_CASH = 10_000.0
FEE = 0.001  # 0.1% per trade, roughly what exchanges charge


def fetch_daily_closes(product="BTC-USD", days=300):
    # Coinbase public market data: no account or key needed. At most 300 days per request.
    import time
    end, rows = int(time.time()), []
    while days > 0:
        n = min(days, 300)
        url = (f"https://api.exchange.coinbase.com/products/{product}/candles?granularity=86400"
               f"&start={end - n * 86400}&end={end}")
        req = urllib.request.Request(url, headers={"User-Agent": "papertrade"})
        rows += json.load(urllib.request.urlopen(req, timeout=15))
        end, days = end - n * 86400, days - n
    rows = sorted({r[0]: r for r in rows}.values(), key=lambda r: r[0])  # oldest first; each row is [time, low, high, open, close, volume]
    return [(r[0], r[4]) for r in rows]


def sma(values, n):
    return sum(values[-n:]) / n


def backtest(closes, short_n=SHORT, long_n=LONG):
    cash, coins, trades = START_CASH, 0.0, []
    prices = [p for _, p in closes]
    for i in range(long_n, len(prices)):
        short, long_ = sma(prices[:i + 1], short_n), sma(prices[:i + 1], long_n)
        price = prices[i]
        if short > long_ and coins == 0:
            coins = cash * (1 - FEE) / price
            cash = 0.0
            trades.append(("BUY", closes[i][0], price))
        elif short < long_ and coins > 0:
            cash = coins * price * (1 - FEE)
            coins = 0.0
            trades.append(("SELL", closes[i][0], price))
    final = cash + coins * prices[-1]
    hold = START_CASH * prices[-1] / prices[long_n]  # just buying on day long_n and holding
    return final, hold, trades


def _self_check():
    # Price goes up then down: we should buy once on the way up and sell once on the way down.
    fake = [(d, p) for d, p in enumerate(list(range(100, 160)) + list(range(160, 100, -1)))]
    _, _, trades = backtest(fake)
    assert [t[0] for t in trades] == ["BUY", "SELL"], trades


if __name__ == "__main__":
    import datetime
    _self_check()
    closes = fetch_daily_closes()
    final, hold, trades = backtest(closes)
    day = lambda t: datetime.date.fromtimestamp(t).isoformat()
    print(f"Bitcoin, {day(closes[0][0])} to {day(closes[-1][0])}, ${START_CASH:,.0f} fake money\n")
    for side, t, price in trades:
        print(f"  {day(t)}  {side:<4}  at ${price:,.0f}")
    print(f"\nStrategy ended with: ${final:,.2f}  ({(final / START_CASH - 1) * 100:+.1f}%)")
    print(f"Buy and hold:        ${hold:,.2f}  ({(hold / START_CASH - 1) * 100:+.1f}%)")
