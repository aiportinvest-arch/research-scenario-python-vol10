"""가상 자료: 백분위와 국면 경계를 미래 자료 없이 정하면 무엇이 달라지나."""
import numpy as np

rng = np.random.default_rng(5)
n = 240                                            # 월 수
fear = np.zeros(n)                                 # 겁 지표(클수록 겁)
for t in range(1, n):
    fear[t] = 0.8 * fear[t - 1] + rng.normal(0, 1) + (0.03 if t > 150 else 0)
fear[60:72] += 5.0                                 # 한 차례 큰 충격
fear[200:206] += 3.0                               # 작은 충격

def pct(sample, v):
    s = np.sort(sample)
    return np.searchsorted(s, v, side="right") / len(s)

full = np.array([100 * (1 - pct(fear, v)) for v in fear])
expand = np.array([100 * (1 - pct(fear[:i + 1], fear[i])) if i >= 23 else np.nan
                   for i in range(n)])
ok = ~np.isnan(expand)
gap = np.abs(full - expand)[ok]
print(f"지수 차이 평균 {gap.mean():.1f}, 최대 {gap.max():.0f}")
for t in (40, 100, 180, n - 1):
    print(f" {t:3d}월: 전 기간 {full[t]:3.0f} / 그때까지 {expand[t]:3.0f}")

def terciles(train, v):
    a, b = np.quantile(train, [1 / 3, 2 / 3])
    return 0 if v <= a else (1 if v <= b else 2)

names = ["평온", "보통", "불안"]
lab_full = [terciles(fear, fear[t]) for t in range(n)]
lab_exp = [terciles(fear[:t + 1], fear[t]) for t in range(n)]
diff = [t for t in range(23, n) if lab_full[t] != lab_exp[t]]
print(f"국면 이름이 달라진 달: {len(diff)}/{n - 23}")
for k in range(3):
    print(f" {names[k]}: 전 기간 {lab_full[23:].count(k):3d}달,"
          f" 그때까지 {lab_exp[23:].count(k):3d}달")

# 24개월 이동 상관의 부호 바뀜
x = rng.normal(0, 1, n)
sign = np.where(np.arange(n) < 140, 0.6, -0.6)
y = sign * x + rng.normal(0, 0.8, n)
roll = np.array([np.corrcoef(x[e - 23:e + 1], y[e - 23:e + 1])[0, 1]
                 for e in range(23, n)])
first_neg = 23 + int(np.argmax(roll < 0))
print(f"실제 부호가 바뀐 달 140, 24개월 상관이 0 아래로 간 달 {first_neg}")
