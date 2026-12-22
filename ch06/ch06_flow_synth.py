"""가상 자료: 물가 '수준' 충격을 월 흐름(연율)으로 바꾸고 전년비를 본다."""
import numpy as np

H = 18
shock = np.zeros(H)
shock[2] = -10.0                                # 가상: 3번째 달에 원가 -10%
beta = 0.50                                     # 가상: 10% 당 물가 수준 0.50%p

lvl = beta / 10 * shock                         # 그 달에 생긴 물가 수준 변화(%)
prev = np.r_[0.0, lvl[:-1]]
flow = 12 * 0.5 * (lvl + prev)                  # 두 달에 나눠 싣고 연율로
print("흐름(연율 %p), 1~6개월:", [round(float(v), 2) for v in flow[:6]])
print(f"흐름 합/12 = {flow.sum() / 12:.3f}%  (수준 변화 {lvl.sum():.3f}%)")

base = np.full(H + 11, 3.0)                     # 과거 11개월 + 앞으로 H개월, 연 3%
base[11:] += flow
yoy = np.array([base[i:i + 12].mean() for i in range(H)])
print()
for m in (1, 3, 4, 12, 14, 15, 16):
    print(f"{m:2d}개월 전년비 {yoy[m - 1]:.3f}%")

# 2차 파급: 3~6개월 뒤에 네 번 나눠 싣는다
lvl2 = 0.20 / 10 * shock
second = np.zeros(H)
for k in range(3, 7):
    second[k:] += 12 * lvl2[:H - k] / 4
print()
print("2차 파급이 있는 달:", [i + 1 for i in range(H) if abs(second[i]) > 1e-12])
print(f"2차 파급 합/12 = {second.sum() / 12:.3f}%")

# 내려갈 물가 수준을 여러 달에 편다
R, D, start = 0.6, 8, 5                         # 가상: 수준 -0.6% 를 8개월에
extra = np.zeros(H)
t = np.arange(1, H + 1)
extra[(t >= start) & (t < start + D)] = -12 * R / D
print()
print(f"월 흐름 {extra.min():.2f}%p 가 {int((extra != 0).sum())}개월, 합/12 = {extra.sum() / 12:.2f}%")
