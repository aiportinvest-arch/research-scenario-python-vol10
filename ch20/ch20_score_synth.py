"""가상 자료: 채점 줄을 따로 덧붙이고 요약을 만든다."""
import numpy as np


rng = np.random.default_rng(7)
Z = 1.2815516                      # 정규분포 90% 분위
ranged, events = [], []
for i in range(30):                # 범위 예측 30건
    sd = rng.uniform(0.02, 0.05)
    real = rng.standard_t(4) * sd / np.sqrt(2)
    ranged.append({"inside": bool(abs(real) < Z * sd),
                   "brier": (0.5 - (real > 0)) ** 2})
for i in range(6):                 # 확률 0.15 를 말한 사건 예측 6건
    happened = rng.random() < 0.15
    events.append({"brier": (0.15 - happened) ** 2})

def summary(rows):
    r = [x for x in rows if "inside" in x]
    hit = round(sum(x["inside"] for x in r) / len(r), 3) if r else None
    brier = round(float(np.mean([x["brier"] for x in rows])), 4) if rows else None
    badge = "표본 축적 중" if len(rows) < 20 else "표시"
    return f"채점 {len(rows)} · 적중 {hit} · 브라이어 {brier} · {badge}"

for name, rows in [("없음", []), ("범위 12", ranged[:12]), ("범위 30", ranged),
                   ("사건 6", events), ("전부", ranged + events)]:
    print(f"{name}: {summary(rows)}")

total = len(ranged) + len(events)
hits = sum(x["inside"] for x in ranged)
print(f"채점 줄 {total}개 · 범위 안 {hits}건 · 범위 밖 {len(ranged) - hits}건")
