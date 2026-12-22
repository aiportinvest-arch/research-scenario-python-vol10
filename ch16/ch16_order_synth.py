"""가상 자료: 주문을 내지 않는 규칙 봇의 최소 모형(오늘 결정, 다음 날 체결)."""
import numpy as np

CAPITAL = 10_000.0
COST = 0.001  # 편도 비용률(설명용)
WIN = 5       # 평균선 길이(설명용)

# 가상 가격 16일치
price = np.array([100, 101, 103, 102, 105, 107, 106, 104,
                  101, 99, 98, 100, 103, 106, 108, 109], float)

cash, units, pending = CAPITAL, 0.0, None
for day, p in enumerate(price):
    # 1) 어제 걸어 둔 목표 비중을 오늘 가격으로 체결
    if pending is not None:
        equity = cash + units * p
        delta = pending * equity - units * p
        if delta < -1e-6:                      # 파는 쪽
            fee = -delta * COST
            units += delta / p
            cash += -delta - fee
            print(f"{day:2d}일 매도 ${-delta:9.2f} 비용 ${fee:6.2f}")
        elif delta > 1e-6:                     # 사는 쪽
            spend = min(delta, cash / (1 + COST))
            fee = spend * COST
            units += spend / p
            cash -= spend + fee
            print(f"{day:2d}일 매수 ${spend:9.2f} 비용 ${fee:6.2f}")
        pending = None
    # 2) 오늘 종가까지만 보고 다음 목표를 정한다
    if day >= WIN - 1:
        avg = price[day - WIN + 1: day + 1].mean()
        target = 1.0 if p > avg else 0.0
        held = 1.0 if units > 1e-9 else 0.0
        if target != held:
            pending = target

equity = cash + units * price[-1]
print(f"끝 잔고 ${equity:,.2f}  (남은 현금 ${cash:,.2f})")
print(f"같은 기간 그대로 보유 ${CAPITAL * price[-1] / price[0]:,.2f}")
