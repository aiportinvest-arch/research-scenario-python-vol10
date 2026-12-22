"""가상 자료: 경로 뭉치에서 부채꼴의 띠·세로축·화면 좌표를 만든다."""
import numpy as np

rng = np.random.default_rng(5)
H, N = 24, 4000
steps = rng.normal(0, 0.25, (N, H))
paths = 3.0 + np.cumsum(steps, axis=1) * 0.6            # 가상의 24개월 경로

fan = np.quantile(paths, [0.05, 0.25, 0.5, 0.75, 0.95], axis=0).T
print("개월 |   5%    25%    50%    75%    95%")
for m in (1, 6, 12, 24):
    print(f"{m:3d}  |", "  ".join(f"{v:5.2f}" for v in fan[m - 1]))

lo = np.floor(min(1.5, fan[:, 0].min()) * 2) / 2 - 0.2    # 0.5 단위로 내림
hi = np.ceil(max(2.5, fan[:, 4].max()) * 2) / 2 + 0.2
W, HPX = 600, 300


def x_of(t):
    return 40 + (W - 52) * t / (H - 1)


def y_of(v):
    return HPX - 24 - (HPX - 36) * (v - lo) / (hi - lo)


print(f"\n세로축 {lo:.1f} ~ {hi:.1f}")
upper = [(x_of(t), y_of(fan[t, 4])) for t in range(H)]
lower = [(x_of(t), y_of(fan[t, 0])) for t in reversed(range(H))]
outline = upper + lower
print(f"띠 윤곽의 점 {len(outline)}개: 첫 점 ({outline[0][0]:.0f}, {outline[0][1]:.0f}),"
      f" 끝 점 ({outline[-1][0]:.0f}, {outline[-1][1]:.0f})")

# 값이 바뀔 때 한 화면마다 차이의 12% 씩 다가간다
shown, target = 2.0, 3.0
for frame in range(1, 61):
    shown += (target - shown) * 0.12
    if frame in (1, 10, 30, 60):
        print(f"{frame:2d}번째 화면: {shown:.4f}")
