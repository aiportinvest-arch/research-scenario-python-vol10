"""가상 자료: '처음 걸린 날'을 찾고, 겹침이 판정을 얼마나 흔드는지 센다."""
import numpy as np

K, AFTER, DAYS = 3, 15, 1500


def hits(change, threshold, gap):
    found, last = [], -10 ** 9
    for i in range(K + 1, DAYS - AFTER):
        now = change[i] <= threshold
        before = change[i - 1] <= threshold
        if now and not before and i - last >= gap:
            found.append(i)
            last = i
    return found


def percentile(rng, after, idx):
    med = np.median(after[idx])
    rand = after[rng.integers(0, len(after), (400, len(idx)))]
    return 100 * np.mean(np.median(rand, axis=1) < med)


rng = np.random.default_rng(11)
count = {1: [], 15: []}
extreme = {1: 0, 15: 0}
for world in range(200):                 # 아무 구조 없는 가상 가격 200벌
    price = 100 * np.exp(np.cumsum(rng.normal(0, 0.01, DAYS)))
    change = np.zeros(DAYS)
    change[K:] = (price[K:] / price[:-K] - 1) * 100
    after = (price[AFTER:] / price[:-AFTER] - 1) * 100
    for gap in (1, 15):
        idx = hits(change, -2.0, gap)
        pct = percentile(rng, after, idx)
        count[gap].append(len(idx))
        extreme[gap] += int(pct >= 95 or pct <= 5)

print("간격 | 평균 횟수 | '뚜렷이 다름' 판정 비율")
for gap in (1, 15):
    print(f"{gap:4d} | {np.mean(count[gap]):7.1f}   |"
          f" {extreme[gap] / 200:6.1%}")
print("참고: 95 이상과 5 이하를 합치면 이름값은 10% 구간이다.")
