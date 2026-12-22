"""가상 자료: 가중 분위수, 새 관측에 따른 가중치 갱신, 유효 경로 수."""
import numpy as np

def wq(x, w, qs):
    """값 x 를 크기순으로 놓고 누적 가중치가 q 를 넘는 첫 값을 고른다."""
    i = np.argsort(x)
    cw = np.cumsum(w[i]) / np.sum(w)
    return [float(x[i][np.searchsorted(cw, q)]) for q in qs]

x = np.array([1.0, 4.0, 2.0, 5.0, 3.0])
w = np.array([0.1, 0.1, 0.4, 0.1, 0.3])
print("작은 예 P10/50/90:", wq(x, w, [.1, .5, .9]))
print("같은 값에 균등 가중:", wq(x, np.ones(5), [.1, .5, .9]))

rng = np.random.default_rng(11)
N = 20_000
regime = rng.random(N) < 0.5                    # 가상: 두 국면이 반반
mom = np.where(regime, rng.normal(0.20, 0.06, N), rng.normal(0.32, 0.06, N))

def update(obs, noise):
    w = np.exp(-0.5 * ((mom - obs) / noise) ** 2)
    ess = w.sum() ** 2 / (w ** 2).sum()
    return float(np.sum(w * regime) / w.sum()), int(ess)

print()
print(f"갱신 전 낮은 국면 비중 {regime.mean():.3f}, 경로 {N}")
for obs in (0.15, 0.26, 0.40):
    p, ess = update(obs, 0.05)
    print(f"관측 {obs:.2f} -> 낮은 국면 {p:.3f}, 유효 경로 {ess}")

print()
print("관측 잡음 폭을 바꾸기(관측 0.15)")
for noise in (0.01, 0.05, 0.30):
    p, ess = update(0.15, noise)
    print(f"  잡음 {noise:.2f}: 낮은 국면 {p:.3f}, 유효 경로 {ess}")

print()
p, ess = update(0.80, 0.02)
print(f"분포 밖 관측 0.80: 유효 경로 {ess}")
