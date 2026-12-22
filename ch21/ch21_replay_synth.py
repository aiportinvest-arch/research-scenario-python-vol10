"""가상 자료: 그때까지의 자료만으로 매달 범위를 만들고 뒤에 채점하는 재연."""
import math
import numpy as np

H, Z, WIN = 21, 1.2815516, 63
rng = np.random.default_rng(11)

# 변동성이 뭉치는 가상 일별 수익률 (하루 = 1칸, 한 달 = 21칸)
n = WIN + H * 241
var = np.empty(n)
ret = np.empty(n)
var[0] = 0.01 ** 2
for t in range(n):
    if t:
        var[t] = 2e-6 + 0.09 * ret[t - 1] ** 2 + 0.89 * var[t - 1]
    ret[t] = math.sqrt(var[t]) * rng.standard_t(6) / math.sqrt(1.5)


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


pits, widths = [], []
for i in range(WIN - 1, n - H, H):
    past = ret[i - WIN + 1:i + 1]           # i 번째 날까지만 본다
    sd = past.std(ddof=1) * math.sqrt(H)
    real = ret[i + 1:i + H + 1].sum()       # i 다음 날부터 21칸
    pits.append(phi(real / sd))
    widths.append(2 * Z * sd)

pit = np.array(pits)
inside = np.mean((pit > 0.1) & (pit < 0.9))
print(f"판정한 달 {len(pit)}")
print(f"범위 안 {inside:.1%} · 아래 {np.mean(pit <= 0.1):.1%}"
      f" · 위 {np.mean(pit >= 0.9):.1%}")
print(f"평균 범위 폭 {np.mean(widths):.1%}")
bins = np.histogram(pit, bins=10, range=(0, 1))[0]
print("보정 그림 (열 칸, 고르면 칸마다", len(pit) // 10, "개)")
for k, b in enumerate(bins):
    print(f"  {k / 10:.1f}~{(k + 1) / 10:.1f} {b:3d} {'#' * (b // 2)}")

# 같은 점수를 상수 폭(전체 기간 표준편차)과 비교: 사후 정보가 섞인 기준
flat = ret.std(ddof=1) * math.sqrt(H)
idx = range(WIN - 1, n - H, H)
real = np.array([ret[i + 1:i + H + 1].sum() for i in idx])
print(f"전 기간 고정 폭이면 범위 안 {np.mean(np.abs(real) < Z * flat):.1%}")
