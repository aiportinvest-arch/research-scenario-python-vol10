"""가상 자료: 밴드 리밸런싱과 매번 리밸런싱의 거래 횟수 비교."""
import numpy as np

rng = np.random.default_rng(7)
DAYS = 500
# 가상 자산 두 개: 흔들림이 큰 것과 작은 것
ret = np.column_stack([rng.normal(0.0004, 0.012, DAYS),
                       rng.normal(0.0001, 0.003, DAYS)])
BASE = np.array([0.6, 0.4])
COST = 0.0005


def run(band, every):
    """band 보다 벗어난 점검일에만 BASE 로 되돌린다."""
    value = BASE * 10_000.0
    trades, paid = 0, 0.0
    for day in range(DAYS):
        value = value * (1 + ret[day])
        if day % every:
            continue
        total = value.sum()
        drift = np.abs(value / total - BASE).max()
        if drift > band:
            moved = np.abs(BASE * total - value).sum()
            fee = moved * COST
            value = BASE * (total - fee)
            trades += 1
            paid += fee
    return value.sum(), trades, paid


print("밴드     점검   되돌림  비용($)   끝 잔고($)")
for band in (0.0, 0.02, 0.05):
    for every in (1, 21):
        end, n, paid = run(band, every)
        name = "매일" if every == 1 else "21일"
        print(f"{band:4.0%}    {name:5s} {n:5d} {paid:8.2f} {end:11,.2f}")
