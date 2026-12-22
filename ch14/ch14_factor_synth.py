"""가상 자료: 시장 요인 + 고유 요인으로 보유 종목 1년 수익을 흔든다."""
import numpy as np

N = 40000
MV = 0.18                                   # 시장 연 변동성(가상)
ASSETS = {"가": (0.45, 1.3), "나": (0.30, 1.0), "다": (0.20, 0.2)}
AMT = np.array([5000.0, 3000.0, 2000.0])


def run(mu, vm, seed=3, floor=0.05):
    r = np.random.default_rng(seed)
    zm = r.standard_normal(N)
    out = []
    for vol, beta in ASSETS.values():
        idio = np.sqrt(max(floor ** 2, vol ** 2 - (beta * MV * vm) ** 2))
        ret = beta * (mu + MV * vm * zm) + idio * r.standard_normal(N)
        out.append(np.maximum(-0.95, ret))
    return np.array(out)


def show(label, x):
    port = AMT @ x / AMT.sum()
    cut = np.quantile(port, 0.10)
    bad = port <= cut
    part = AMT * x[:, bad].mean(axis=1) / AMT.sum()
    print(f"{label}: P10 {cut:+.1%}  P50 {np.median(port):+.1%}"
          f"  -10% 아래 {np.mean(port < -0.10):.0%}")
    print("   종목 표준편차 " + " ".join(f"{s:.0%}" for s in x.std(axis=1))
          + f" | 전체 {port.std():.1%}"
          + f" | 상관(가,나) {np.corrcoef(x[0], x[1])[0, 1]:.2f}")
    print("   나쁜 10% 기여 " + " ".join(f"{p:+.1%}" for p in part)
          + f" 합 {part.sum():+.1%}")


show("평상(배수 1.00)", run(0.06, 1.00))
show("위기(배수 1.45)", run(-0.09, 1.45))
show("위기, 평균 이동 없이", run(0.06, 1.45))
print("고유 몫(가, 배수 1.00/1.45/2.00):",
      " ".join(f"{np.sqrt(max(0.05**2, 0.45**2 - (1.3*MV*v)**2)):.1%}"
               for v in (1.0, 1.45, 2.0)))
