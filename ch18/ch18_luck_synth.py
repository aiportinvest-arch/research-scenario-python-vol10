"""가상 자료: 실력이 없는 전략을 많이 만들수록 '최고'가 높아진다."""
import numpy as np

DAYS, SPLIT = 2000, 1200          # 앞 1200일로 고르고 뒤 800일로 확인
rng = np.random.default_rng(5)
market = rng.normal(0.0, 0.01, DAYS)   # 추세가 없는 가상 시장

N_MAX = 3000
# 전략 = 무작위 보유/비보유 신호 (20일 단위로 바뀜)
blocks = rng.integers(0, 2, size=(N_MAX, DAYS // 20))
signal = np.repeat(blocks, 20, axis=1)
ret = signal * market


def sharpe(x):
    """전략별 연율 샤프(행 = 전략)."""
    return x.mean(axis=1) / x.std(axis=1, ddof=1) * np.sqrt(252)


inside = sharpe(ret[:, :SPLIT])
outside = sharpe(ret[:, SPLIT:])

print("전략 수  고른 구간 최고  그 전략의 확인 구간  확인 구간 중앙값")
for n in (1, 10, 100, 1000, 3000):
    best = int(np.argmax(inside[:n]))
    print(f"{n:6d} {inside[best]:13.2f} {outside[best]:17.2f}"
          f" {np.median(outside[:n]):15.2f}")

both = ((inside > 0.5) & (outside > 0.5)).sum()
print(f"두 구간 모두 0.5 를 넘은 전략: {N_MAX}개 중 {both}개")
