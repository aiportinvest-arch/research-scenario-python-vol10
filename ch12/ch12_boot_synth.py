"""가상 자료: 사건 중앙값의 블록 부트스트랩 구간과 무작위 날짜 백분위."""
import numpy as np

rng = np.random.default_rng(12)
T = 2500
ret = rng.standard_t(5, T) * 0.9                  # 주가형 자산의 일별 변화(%)
rate = rng.standard_t(5, T) * 5.0                 # 금리형 자산의 일별 변화(bp)
for s, shift in ((ret, 0.12), (rate, 0.3)):       # 사건 뒤 20일에 작은 밀림
    for i in range(100, T - 30, 160):
        s[i:i + 20] += shift
EVENTS = list(range(100, T - 30, 160))

def move(s, i, win=20):
    return float(s[i:i + win].sum())

def boot(vals, B=500):
    """날짜순 사건을 이웃끼리 묶어 다시 뽑고 중앙값의 5~95% 를 낸다."""
    r = np.random.default_rng(1)
    n = len(vals)
    block = max(1, int(np.ceil(np.cbrt(n))))
    meds = []
    for _ in range(B):
        take = []
        while len(take) < n:
            start = r.integers(n)
            take += [vals[(start + j) % n] for j in range(block)]
        meds.append(np.median(take[:n]))
    return np.quantile(meds, [0.05, 0.95]), block

def random_pct(s, n, observed, D=400):
    """아무 날 n개로 만든 중앙값 D개 가운데 관측 중앙값의 위치."""
    r = np.random.default_rng(2)
    meds = np.array([np.median([move(s, i) for i in r.integers(0, T - 20, n)])
                     for _ in range(D)])
    return (np.sum(meds < observed) + np.sum(meds == observed) / 2) / D * 100

result = {}
for name, s, unit in (("주가형", ret, "%"), ("금리형", rate, "bp")):
    print(f"[{name}]")
    for n in (3, 6, 15):
        vals = [move(s, i) for i in EVENTS[:n]]
        m = float(np.median(vals))
        (lo, hi), block = boot(vals)
        p = random_pct(s, n, m)
        print(f" n={n:2d} 블록 {block} 중앙 {m:+6.1f}{unit}"
              f" 구간 {lo:+6.1f}~{hi:+6.1f} 백분위 {p:3.0f}")
    result[name] = (m, p)

a, b = result["주가형"], result["금리형"]
print("숫자 크기로 고르기 :", "금리형" if abs(b[0]) > abs(a[0]) else "주가형")
print("백분위 거리로 고르기:",
      "금리형" if abs(b[1] - 50) > abs(a[1] - 50) else "주가형")
