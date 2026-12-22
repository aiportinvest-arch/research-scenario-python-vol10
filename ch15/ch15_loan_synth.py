"""가상 자료: 원리금 균등 상환, 재산정, 고정·변동 손익분기 금리."""

BAL, YEARS, RATE = 300_000_000, 20, 5.0          # 가상의 대출
PASS, RESET = 0.7, 12                            # 전달 비율, 재산정 주기(월)


def schedule(rate_of_month, bal=BAL, n=YEARS * 12):
    total, pays = 0.0, []
    for m in range(n):
        i = rate_of_month(m) / 100 / 12
        left = n - m
        pay = bal * i / (1 - (1 + i) ** -left) if i > 0 else bal / left
        interest = bal * i
        total += interest
        bal -= pay - interest
        pays.append(pay)
    return total, pays, bal


def variable(path):
    """path[k]: k번째 달의 정책금리 변화(%p). 재산정 때만 반영한다."""
    def rate(m):
        if m < RESET:
            return RATE
        k = min(len(path) - 1, m // RESET * RESET)
        return max(0.5, RATE + path[k] * PASS)
    return rate


paths = {"내림": [-min(m, 18) / 18 for m in range(24)],
         "그대로": [0.0] * 24,
         "오름": [min(m, 18) / 12 for m in range(24)]}
share = {"내림": 0.3, "그대로": 0.5, "오름": 0.2}
expected = 0.0
for name, p in paths.items():
    total, pays, rest = schedule(variable(p))
    expected += share[name] * total
    print(f"{name:<4} 총이자 {total / 1e4:8,.0f}만  "
          f"1·13·25개월 {pays[0] / 1e4:.1f} / {pays[12] / 1e4:.1f}"
          f" / {pays[24] / 1e4:.1f}만  끝 잔액 {abs(rest):.0f}")
lo, hi = 0.0, 15.0
for _ in range(40):                              # 이분법
    mid = (lo + hi) / 2
    if schedule(lambda m: mid)[0] > expected:
        hi = mid
    else:
        lo = mid
print(f"가중 변동 총이자 {expected / 1e4:,.0f}만 → 손익분기 고정 {lo:.3f}%")
save = schedule(lambda m: RATE)[1][0] - schedule(lambda m: 4.6)[1][0]
cost = BAL * 0.012
print(f"4.6%로 갈아타면 첫 달 {save / 1e4:.1f}만 절감, "
      f"비용 {cost / 1e4:.0f}만 회수 {cost / save:.0f}개월")
