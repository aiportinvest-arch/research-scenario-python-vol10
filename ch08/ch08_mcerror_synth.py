"""가상 자료: 난수 오차와 가정 오차는 크기가 다르다."""
import numpy as np

def toy(n, seed, neutral=3.0, th=0.5):
    """가상 모형: 금리 4.0 에서 (4.0 - 적정) 이 문턱을 넘는 경로의 비율."""
    rng = np.random.default_rng(seed)
    rstar = neutral + rng.normal(0, 0.6, n)
    return float(np.mean(4.0 - rstar > th + rng.uniform(0, 0.5, n)))

base = toy(20_000, 0)
print(f"기준 확률 {base:.3f}")
for n in (500, 2_500, 20_000):
    vals = np.array([toy(n, s) for s in range(200)])
    theory = np.sqrt(base * (1 - base) / n)
    print(f"경로 {n:6d}: 씨앗 200개 표준편차 {vals.std(ddof=1):.4f}  식 {theory:.4f}")

print()
print("가정 하나를 범위 양 끝에 고정(씨앗은 같게)")
rows = []
for name, lo, hi in (("neutral", 2.6, 3.4), ("th", 0.4, 0.6)):
    a = toy(20_000, 0, **{name: lo})
    b = toy(20_000, 0, **{name: hi})
    rows.append((abs(b - a), name, a, b))
for swing, name, a, b in sorted(rows, reverse=True):
    print(f"  {name:8s} 하단 {a:.3f}  상단 {b:.3f}  폭 {swing:.3f}")

print()
print("씨앗을 다르게 하고 비교하면(같은 가정)")
diff = [abs(toy(500, s) - toy(500, s + 1000)) for s in range(200)]
print(f"  경로 500: 가짜 차이의 90% 분위 {np.quantile(diff, .9):.3f}")
