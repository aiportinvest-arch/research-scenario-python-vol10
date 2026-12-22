"""가상 자료: 사건 날짜를 거래일에 맞추고 N거래일 변화를 계산한다."""
from bisect import bisect_left
from datetime import date, timedelta

import numpy as np

rng = np.random.default_rng(7)
days, d = [], date(2030, 1, 1)
while len(days) < 300:
    if d.weekday() < 5:                      # 주말은 거래일이 아니다
        days.append(d.isoformat())
    d += timedelta(days=1)
price = 100 * np.exp(np.cumsum(rng.normal(0, 0.012, len(days))))
# 긴 자료(전 기간)와 짧은 자료(마지막 120일만 있음)
long_s = list(price)
short_s = [None] * 180 + list(price[180:] * 1.5)

def at(d):
    """d 이상인 첫 거래일 위치. 자료 범위 밖이면 -1."""
    if d < days[0] or d > days[-1]:
        return -1
    return bisect_left(days, d)

def ev_ret(series, d, win):
    """사건 전날 종가 → 사건일 포함 win번째 종가의 변화(%)."""
    i = at(d)
    if i < 1 or i + win - 1 >= len(series):
        return None
    a, b = series[i - 1], series[i + win - 1]
    if a is None or b is None:
        return None
    return (b / a - 1) * 100

def median(xs):
    v = sorted(x for x in xs if x is not None)
    n = len(v)
    if not n:
        return None
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


events = ["2030-02-09", "2030-04-15", "2030-07-20",
          "2030-10-01", "2030-12-02", "2031-03-01"]
print("사건일       맞춘 거래일   긴 자료   짧은 자료")
rows = []
for e in events:
    i = at(e)
    a, b = ev_ret(long_s, e, 20), ev_ret(short_s, e, 20)
    rows.append((a, b))
    f = lambda v: "   —  " if v is None else f"{v:+5.1f}%"
    print(f"{e}  {days[i] if i >= 0 else '범위 밖':>10}   {f(a)}   {f(b)}")
for name, col in (("긴 자료", 0), ("짧은 자료", 1)):
    v = [r[col] for r in rows if r[col] is not None]
    up = sum(x > 0 for x in v) / len(v)
    print(f"{name}: n={len(v)} 중앙 {median(v):+.1f}% 오른 비율 {up:.0%}")
