"""가상 자료: 위험을 먼저 판정하고 그다음 비중을 정하는 순서."""
import numpy as np

rng = np.random.default_rng(23)
DAYS = 1500
# 가상 시장: 조용한 국면과 거친 국면이 번갈아 온다
rough = np.zeros(DAYS, bool)
for t in range(1, DAYS):
    rough[t] = rng.random() < (0.95 if rough[t - 1] else 0.012)
ret = np.where(rough, rng.normal(-0.001, 0.022, DAYS),
               rng.normal(0.0006, 0.008, DAYS))

GAMMA, CAP, MU = 4.0, 0.7, 0.05     # 모두 설명용 값


def weights(use_flag):
    w = np.zeros(DAYS)
    for t in range(60, DAYS):
        past = ret[t - 20:t]                 # 어제까지만 본다
        var = past.var(ddof=1) * 252
        base = min(CAP, MU / (GAMMA * var))
        flag = past.std() > ret[:t].std() * 1.5
        w[t] = base * (0.6 if use_flag and flag else 1.0)
    return w


def stats(w):
    daily = w[60:] * ret[60:]
    value = np.cumprod(1 + daily)
    peak = np.maximum.accumulate(value)
    return (value[-1] - 1, daily.std() * np.sqrt(252),
            (value / peak - 1).min(), w[60:].mean())


print("방식            누적    변동성  최대낙폭  평균 비중")
for name, w in (("상한 그대로 보유", np.full(DAYS, CAP)),
                ("분산 반비례", weights(False)),
                ("+위험 판정 계수", weights(True))):
    total, vol, mdd, avg = stats(w)
    print(f"{name:12s} {total:8.1%} {vol:7.1%} {mdd:8.1%} {avg:8.0%}")
