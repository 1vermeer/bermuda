"""Lesson 2: try many settings, and see why the "best" one on old data can fail later.

Run:  python3 papertrade/compare.py
We split ~4 years of Bitcoin prices in two. We pick the best settings using only
the older part ("training"), then check them on the newer part ("test"), which
they have never seen. A big drop from training to test is called overfitting.
"""
import datetime
from backtest import START_CASH, backtest, fetch_daily_closes

SETTINGS = [(s, l) for s in (5, 10, 20, 50) for l in (20, 30, 50, 100, 200) if s < l]


def pct(x):
    return f"{(x / START_CASH - 1) * 100:+7.1f}%"


closes = fetch_daily_closes(days=1500)
split = len(closes) * 2 // 3
train = closes[:split]
day = lambda i: datetime.date.fromtimestamp(closes[i][0]).isoformat()
print(f"Training: {day(0)} to {day(split - 1)}    Test: {day(split)} to {day(-1)}\n")
print("short/long   training    test")

rows = []
for s, l in SETTINGS:
    tr, _, _ = backtest(train, s, l)
    te, hold, _ = backtest(closes[split - l:], s, l)  # include l warm-up days so averages exist on day one
    rows.append((tr, te, s, l, hold))
    print(f"  {s:>3}/{l:<3}    {pct(tr)}  {pct(te)}")

best = max(rows)
print(f"\nBest on training: {best[2]}/{best[3]} made {pct(best[0]).strip()} there,")
print(f"then {pct(best[1]).strip()} on the test years it had not seen.")
print(f"Buy and hold over the test years: {pct(best[4]).strip()}")
print(f"Average of all settings on test:  {pct(sum(r[1] for r in rows) / len(rows)).strip()}")
