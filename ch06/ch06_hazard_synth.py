"""가상 자료: '몇 달 안에 일어날 확률'에서 일어나는 달을 뽑는다."""
import numpy as np

def monthly_hazard(p_within, months):
    """months 안에 일어날 확률이 p_within 인 일정 위험률."""
    return -np.log(1 - p_within) / months

def draw_month(rng, p_within, months, n):
    h = monthly_hazard(p_within, months)
    return np.ceil(rng.exponential(1 / h, n)).astype(int)

rng = np.random.default_rng(1)
P, K, N = 0.40, 8, 100_000                      # 가상: 8개월 안 40%
T = draw_month(rng, P, K, N)
print(f"월 위험률 {monthly_hazard(P, K):.4f}")
print(f"{K}개월 안 비율 {np.mean(T <= K):.3f} (목표 {P})")
for m in (2, 4, 8, 16, 24):
    exact = 1 - (1 - P) ** (m / K)
    print(f"{m:2d}개월 안  표본 {np.mean(T <= m):.3f}  식 {exact:.3f}")

print()
print("달마다 확률을 그냥 나누면:", f"{P / K:.4f} ->", f"{1 - (1 - P / K) ** K:.3f}")

# 가능한 가장 이른 달이 있는 사건: 시작을 밀고 남은 구간에 위험률을 편다
first = 3
h_late = monthly_hazard(P, 12 - first + 1)
T_late = first - 1 + np.ceil(rng.exponential(1 / h_late, N)).astype(int)
print()
print(f"가장 이른 달 {first}: 최소값 {T_late.min()}, 12개월 안 {np.mean(T_late <= 12):.3f}")

# 확률 자체가 불확실하면 경로마다 확률을 먼저 뽑는다
pi = rng.beta(4, 6, N)                          # 평균 0.4
h = -np.log(1 - pi) / K
T_mix = np.ceil(rng.exponential(1 / h)).astype(int)
print()
print(f"확률 고정   {K}개월 {np.mean(T <= K):.3f} / 24개월 {np.mean(T <= 24):.3f}")
print(f"확률 뽑기   {K}개월 {np.mean(T_mix <= K):.3f} / 24개월 {np.mean(T_mix <= 24):.3f}")
