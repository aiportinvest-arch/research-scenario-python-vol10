"""가상 자료: 큰 낙폭(고점·바닥·회복)을 찾고 달력일과 거래일로 잰다."""
from datetime import date, timedelta

import numpy as np

rng = np.random.default_rng(21)

def make(start, n, every_day):
    """every_day=True 면 주말도 거래(가상자산형), 아니면 평일만."""
    days, d = [], start
    while len(days) < n:
        if every_day or d.weekday() < 5:
            days.append(d)
        d += timedelta(days=1)
    px = 100 * np.exp(np.cumsum(rng.normal(0.0004, 0.018, n)))
    return days, px

def episodes(days, px, min_depth=-0.20):
    """고점을 새로 쓰기 전까지를 한 번의 낙폭으로 센다."""
    out, peak, trough = [], 0, 0
    for i in range(1, len(px)):
        if px[i] >= px[peak]:                        # 고점 회복
            if px[trough] / px[peak] - 1 <= min_depth:
                out.append((peak, trough, i))
            peak = trough = i
        elif px[i] < px[trough]:
            trough = i
    if px[trough] / px[peak] - 1 <= min_depth:
        out.append((peak, trough, None))             # 아직 회복 못 함
    return out

def med(v):
    return int(round(float(np.median(v)))) if v else None

for name, every in (("주식형(평일)", False), ("가상자산형(매일)", True)):
    days, px = make(date(2030, 1, 1), 1500, every)
    eps = episodes(days, px)
    cal = [(days[t] - days[p]).days for p, t, _ in eps]
    cnt = [t - p for p, t, _ in eps]
    back = [(days[r] - days[t]).days for _, t, r in eps if r is not None]
    deep = min((px[t] / px[p] - 1 for p, t, _ in eps), default=0)
    print(f"{name}: 낙폭 {len(eps)}번, 가장 깊은 {deep:.0%}")
    print(f"  바닥까지 중앙: 달력 {med(cal)}일 / 행 세기 {med(cnt)}일")
    print(f"  바닥→회복 중앙: 달력 {med(back)}일,"
          f" 미회복 {sum(r is None for *_, r in eps)}번")
    for p, t, r in sorted(eps, key=lambda e: px[e[1]] / px[e[0]])[:3]:
        print(f"    {days[p]} → {days[t]} → "
              f"{days[r] if r is not None else '—'} "
              f"{px[t] / px[p] - 1:.0%}")
