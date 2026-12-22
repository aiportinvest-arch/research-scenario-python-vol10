"""가상 자료: 경로 수에 따라 확률 추정이 얼마나 흔들리는지 잰다."""
import numpy as np

TRUE_P = 0.20                        # 설명용 가상 확률
REPEAT = 400
rng = np.random.default_rng(1)

print("경로 수 | 추정 표준편차 | 공식 sqrt(p(1-p)/N) | 90% 폭")
for n in (500, 2500, 4000, 20000):
    est = rng.binomial(n, TRUE_P, REPEAT) / n
    formula = np.sqrt(TRUE_P * (1 - TRUE_P) / n)
    lo, hi = np.quantile(est, [0.05, 0.95])
    print(f"{n:6d} | {est.std() * 100:6.2f}%p | {formula * 100:6.2f}%p | "
          f"{(hi - lo) * 100:5.2f}%p")


def gap_between(n, common):
    """두 가정(20%와 22%)의 차이를 잰다. common 이면 같은 난수를 나눠 쓴다."""
    out = []
    for _ in range(REPEAT):
        u = rng.random(n)
        v = u if common else rng.random(n)
        out.append((v < 0.22).mean() - (u < 0.20).mean())
    out = np.array(out)
    return out.mean() * 100, out.std() * 100


print()
for common in (True, False):
    m, s = gap_between(4000, common)
    name = "같은 난수" if common else "다른 난수"
    print(f"{name}로 잰 차이: 평균 {m:.2f}%p, 흔들림 {s:.2f}%p")
