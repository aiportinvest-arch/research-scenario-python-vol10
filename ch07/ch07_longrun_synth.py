"""가상 자료: 시차 회귀의 장기 계수 b/(1-rho) 가 왜 흔들리는가."""
import numpy as np

def simulate(rho, b_long, n, seed):
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    y = np.zeros(n)
    for t in range(1, n):
        x[t] = 0.95 * x[t - 1] + rng.normal(0, 0.3)
        y[t] = rho * y[t - 1] + (1 - rho) * b_long * x[t] + rng.normal(0, 0.15)
    return x, y

def estimate(x, y):
    X = np.column_stack([np.ones(len(y) - 1), y[:-1], x[1:]])
    coef = np.linalg.lstsq(X, y[1:], rcond=None)[0]
    _, rho_hat, b_short = coef
    return rho_hat, b_short, b_short / (1 - rho_hat)

TRUE_LONG = 1.5                                 # 가상의 참값
for rho in (0.80, 0.95, 0.99):
    rows = np.array([estimate(*simulate(rho, TRUE_LONG, 240, s)) for s in range(500)])
    r, b, lr = rows.T
    print(f"참 rho {rho:.2f}: 추정 rho 중앙 {np.median(r):.3f}, "
          f"장기계수 중앙 {np.median(lr):.2f}, 10~90% {np.quantile(lr, .1):.2f}~{np.quantile(lr, .9):.2f}")

print()
print("같은 단기계수 0.05 를 rho 만 바꿔 읽기")
for rho in (0.90, 0.97, 0.99, 1.004):
    print(f"  rho {rho:.3f} -> 장기계수 {0.05 / (1 - rho):8.2f}")

print()
print("월 관성을 회의 간격(1.5개월)으로 바꾸기")
for rho in (0.90, 0.95, 0.99):
    print(f"  월 {rho:.2f} -> 회의당 {rho ** 1.5:.3f}, 신호 반감기 "
          f"{np.log(0.5) / np.log(rho):.1f}개월")
