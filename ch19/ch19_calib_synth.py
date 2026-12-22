"""가상 자료: 급락 확률 모형을 보정 표·Brier·AUC 로 읽는다."""
import numpy as np

rng = np.random.default_rng(19)
N = 4000
score = rng.normal(0, 1, N)
true_p = 1 / (1 + np.exp(-(score * 1.1 - 2.3)))   # 가상의 참 확률
event = rng.random(N) < true_p

GOOD = true_p                                      # 잘 맞는 확률
LOUD = 1 / (1 + np.exp(-(score * 2.2 - 2.3)))      # 순서는 같고 과장됨
FLAT = np.full(N, event.mean())                    # 늘 같은 값


def auc(p, y):
    """사건일이 비사건일보다 높은 확률을 받는 비율(동점은 절반)."""
    pos, neg = p[y], p[~y]
    neg = np.sort(neg)
    below = np.searchsorted(neg, pos, "left")
    upto = np.searchsorted(neg, pos, "right")
    return float((below + upto).sum() / 2 / (len(pos) * len(neg)))


print(f"관측 {N}건, 사건 비율 {event.mean():.1%}")
print("모형     AUC    Brier")
for name, p in (("보정됨", GOOD), ("과장됨", LOUD), ("평균만", FLAT)):
    brier = np.mean((p - event) ** 2)
    print(f"{name}  {auc(p, event):.3f}  {brier:.4f}")

print()
print("예측 구간(5등분)  예측 평균  실제 비율   건수   (과장됨)")
order = np.argsort(LOUD)
for i, idx in enumerate(np.array_split(order, 5), 1):
    print(f"{i}분위           {LOUD[idx].mean():8.1%} {event[idx].mean():8.1%}"
          f" {len(idx):6d}")
