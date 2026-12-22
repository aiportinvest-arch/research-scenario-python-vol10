"""가상 자료: 적중률은 표본에서 얼마나 흔들리는가, 미리 보기는 무엇을 바꾸는가."""
import math
import numpy as np

rng = np.random.default_rng(3)
p = 0.8

print("1. 참 적중률 80% 일 때 관측 적중률의 90% 범위")
for n in (20, 60, 120, 319):
    hits = rng.binomial(n, p, size=200_000) / n
    lo, hi = np.quantile(hits, [0.05, 0.95])
    se = math.sqrt(p * (1 - p) / n)
    print(f"   {n:3d}개월: {lo:.1%} ~ {hi:.1%}  (표준오차 {se:.1%})")

print("2. 불안한 해가 몰려 나올 때 (12개월 묶음마다 적중률이 다름)")
n, block = 319, 12
means = []
for _ in range(5000):
    q = rng.choice([0.92, 0.68], size=n // block + 1)
    draws = rng.random(n) < np.repeat(q, block)[:n]
    means.append(draws.mean())
lo, hi = np.quantile(means, [0.05, 0.95])
print(f"   319개월: {lo:.1%} ~ {hi:.1%}")

print("3. 범위 폭에 결과 기간이 섞여 들어가면")
Z, H = 1.2815516, 21
sigma = np.where(rng.random(4000) < 0.15, 0.03, 0.008)   # 달마다 다른 흔들림
days = rng.standard_normal((4000, H)) * sigma[:, None]
honest = leaked = 0
for m in range(3, 4000):
    real = days[m].sum()
    past = days[m - 3:m].ravel()              # 직전 석 달
    leak = days[m - 2:m + 1].ravel()          # 판정할 달이 섞임
    honest += abs(real) < Z * past.std(ddof=1) * math.sqrt(H)
    leaked += abs(real) < Z * leak.std(ddof=1) * math.sqrt(H)
print(f"   과거만 : {honest / 3997:.1%}")
print(f"   섞임   : {leaked / 3997:.1%}")
