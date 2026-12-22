"""가상 자료: 미리 계산한 격자에서 값을 보간하고, 격자 밖을 다룬다."""
import numpy as np


def engine(asset, real_return, years=30):
    """느린 계산을 대신하는 연금 현가식: 월 지출 가능액."""
    r = real_return / 12
    n = years * 12
    if abs(r) < 1e-12:
        return asset / n
    return asset * r / (1 - (1 + r) ** -n)


AX = [1e8, 3e8, 6e8, 1e9]                        # 자산 축
RR = [-0.01, 0.01, 0.03, 0.05]                   # 실질수익 축
GRID = [[engine(a, r) for r in RR] for a in AX]


def locate(axis, x, extend=False):
    n = len(axis)
    if x <= axis[0] and not extend:
        return 0, 0.0
    if x >= axis[-1]:
        return n - 2, 1.0
    i = 0
    while i < n - 2 and x > axis[i + 1]:
        i += 1
    return i, (x - axis[i]) / (axis[i + 1] - axis[i])


def look(a, r, extend=False):
    i, u = locate(AX, a, extend)
    j, v = locate(RR, r)
    g = GRID
    s = ((1 - u) * (1 - v) * g[i][j] + u * (1 - v) * g[i + 1][j]
         + (1 - u) * v * g[i][j + 1] + u * v * g[i + 1][j + 1])
    top = a / AX[-1] if a > AX[-1] else 1.0      # 위로는 비례 확대
    return s * top


print("자산(억)  수익   직접 계산   보간      잘라냄/연장")
for a, r in ((4.5e8, 0.02), (6e8, 0.01), (2e9, 0.02), (5e7, 0.02)):
    exact = engine(a, r)
    line = (f"{a / 1e8:6.1f} {r:+6.0%} {exact / 1e4:8.1f}만"
            f" {look(a, r, True) / 1e4:8.1f}만")
    if a < AX[0]:
        line += f"  (자르면 {look(a, r) / 1e4:.1f}만)"
    print(line)
err = [abs(look(a, r, True) / engine(a, r) - 1)
       for a in np.linspace(1e8, 1e9, 37) for r in np.linspace(-.01, .05, 25)]
print(f"격자 안 보간 오차: 최대 {max(err):.2%}, 평균 {np.mean(err):.2%}")
