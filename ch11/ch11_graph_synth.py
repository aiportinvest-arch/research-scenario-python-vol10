"""가상 자료: 같은 연결표에서 '가장 빠른 길'과 '가장 센 길'을 따로 찾는다."""

# (출발, 도착, 계수, 시차 개월) — 설명용 가상 연결
EDGES = [("A", "B", 0.9, 0), ("A", "C", 0.4, 1), ("B", "D", 0.8, 1),
         ("C", "D", 0.9, 4), ("B", "E", 0.3, 0), ("D", "E", 0.7, 2)]


def fastest(src):
    """시차가 0 이어도 한 칸에 최소 0.5 개월이 걸리게 한다."""
    best, queue = {src: 0.0}, [src]
    while queue:
        a = queue.pop(0)
        for f, t, _, lag in EDGES:
            if f == a:
                at = best[a] + max(0.5, lag)
                if t not in best or best[t] > at:
                    best[t] = at
                    queue.append(t)
    return best


def strongest(src):
    """누적 계수의 절댓값이 큰 길을 남기고, 그 길의 시차를 더한다."""
    best, frontier = {src: (1.0, 0, src)}, [src]
    for _ in range(len(EDGES)):
        nxt = []
        for f, t, coef, lag in EDGES:
            if f in frontier:
                c, total, route = best[f]
                if t not in best or abs(c * coef) > abs(best[t][0]):
                    best[t] = (c * coef, total + lag, route + t)
                    nxt.append(t)
        frontier = nxt
    return best


early, strong = fastest("A"), strongest("A")
print("마디 | 가장 빠른 도착 | 가장 센 길 | 계수  | 그 길의 시차")
for node in "BCDE":
    c, lag, route = strong[node]
    print(f"  {node}  | {early[node]:6.1f}개월     | {route:6s}     |"
          f" {c:.3f} | {lag}개월")
