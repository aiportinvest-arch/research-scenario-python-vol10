"""가상 자료: 새 발표 한 건으로 경로에 가중치를 다시 매긴다."""
import numpy as np

rng = np.random.default_rng(3)
N = 20000
# 설명용 가상 세계: 물가 압력이 낮은 길과 높은 길이 반반
high = rng.random(N) < 0.5
next_print = np.where(high, 0.34, 0.22) + rng.normal(0, 0.06, N)
cut = rng.random(N) < np.where(high, 0.10, 0.40)    # 1년 안 인하 여부


def update(observed, noise):
    w = np.exp(-0.5 * ((next_print - observed) / noise) ** 2)
    w /= w.sum()
    ess = 1.0 / np.sum(w ** 2)
    return float(np.sum(w * cut)), float(np.sum(w * high)), ess


print(f"갱신 전: 인하 {cut.mean():.1%}, 높은 길 비중 {high.mean():.1%}")
print("발표값 | 잡음 | 인하 확률 | 높은 길 | 유효 경로")
for observed in (0.18, 0.28, 0.38, 0.60):
    for noise in (0.03, 0.08, 0.20):
        p, h, ess = update(observed, noise)
        print(f" {observed:.2f}  | {noise:.2f} | {p:8.1%} | {h:6.1%} | {ess:8.0f}")

# 두 발표를 차례로 반영하면 가중치를 곱한다
w1 = np.exp(-0.5 * ((next_print - 0.18) / 0.08) ** 2)
w2 = np.exp(-0.5 * ((next_print - 0.38) / 0.08) ** 2)
both = w1 * w2
both /= both.sum()
print(f"\n낮은 발표 뒤 높은 발표(같은 달로 곱한 경우): 인하 {np.sum(both * cut):.1%}")
