"""가상 자료: 국면이 바뀌는 경로 묶음에서 분위수와 표준오차를 읽는다."""
import numpy as np

MONTHS, DPM = 12, 21
VOL, DRIFT = 0.15, 0.06                      # 연율, 설명용
REGIME = {-1: (1.4, -0.05),                  # (변동성 배수, 수익 가감)
          0: (0.9, 0.01),
          1: (1.1, -0.01)}


def paths(n, seed):
    rng = np.random.default_rng(seed)
    value = np.ones(n)
    for month in range(MONTHS):
        # 가상 금리 행동: 내림 15%, 유지 70%, 올림 15%
        act = rng.choice([-1, 0, 1], size=n, p=[0.15, 0.70, 0.15])
        vm = np.array([REGIME[a][0] for a in act])
        add = np.array([REGIME[a][1] for a in act])
        v = VOL * vm
        mean = (DRIFT + add - v * v / 2) / 252
        for _ in range(DPM):
            value *= np.exp(mean + v / np.sqrt(252) * rng.standard_normal(n))
    return value - 1


print("경로 수   P10     중앙값    P90    손실확률  표준오차")
for n in (100, 1000, 10000):
    r = paths(n, seed=3)
    p10, p50, p90 = np.quantile(r, [0.1, 0.5, 0.9])
    p = (r < 0).mean()
    se = np.sqrt(p * (1 - p) / n)
    print(f"{n:6d} {p10:7.1%} {p50:7.1%} {p90:7.1%} {p:7.1%}   ±{se:.1%}")

print()
print("시드만 바꾼 1,000경로의 중앙값:")
meds = [np.median(paths(1000, seed=s)) for s in range(1, 9)]
print("  " + "  ".join(f"{m:.2%}" for m in meds))
print(f"  가장 큰 값 - 가장 작은 값 = {max(meds) - min(meds):.2%}")
