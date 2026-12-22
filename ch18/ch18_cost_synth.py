"""가상 자료: 비용 배수를 올리면 순위가 바뀌고, 격자 보간은 직접 계산에 가깝다."""
import numpy as np

# 가상 규칙 셋: (연 거래 전 수익, 연 회전 횟수)
RULES = {"잦은 거래": (0.14, 60), "가끔 거래": (0.11, 6), "보유": (0.09, 0)}
ONE_WAY = 0.0006          # 1배일 때 편도 비용률


def terminal(gross, turns, mult, years=2):
    """수익은 고르게, 비용은 회전 때마다 잔고에서 뗀다."""
    steps = 252 * years
    every = 252 / turns if turns else None
    value, due = 1.0, 0.0
    for day in range(steps):
        value *= (1 + gross) ** (1 / 252)
        if every:
            due += 1 / every
            while due >= 1:
                value *= 1 - ONE_WAY * mult
                due -= 1
    return value - 1


print("배수  " + "  ".join(f"{k:>7s}" for k in RULES) + "   1위")
for mult in (0, 1, 2, 3, 5, 8):
    r = {k: terminal(*v, mult) for k, v in RULES.items()}
    print(f"{mult:3d}배 " + "  ".join(f"{x:8.2%}" for x in r.values())
          + f"   {max(r, key=r.get)}")

print()
g = {m: terminal(*RULES["잦은 거래"], m) for m in (1, 2)}
for mult in (1.25, 1.5, 1.75):
    f = mult - 1
    approx = g[1] + (g[2] - g[1]) * f
    exact = terminal(*RULES["잦은 거래"], mult)
    print(f"{mult}배: 보간 {approx:.4%}  직접 {exact:.4%}  "
          f"차이 {abs(approx - exact) * 1e4:.2f}bp")
