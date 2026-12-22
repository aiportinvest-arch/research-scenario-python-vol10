"""가상 자료: 같은 상관·같은 분산에서 정규분포와 다변량 t 의 동시 급락 빈도."""
import numpy as np

N = 1_000_000
NU = 5                      # 자유도(설명용)
CORR = np.array([[1.0, 0.6], [0.6, 1.0]])
L = np.linalg.cholesky(CORR)

rng = np.random.default_rng(11)
z = rng.standard_normal((N, 2)) @ L.T          # 상관 있는 정규 난수
chi = rng.chisquare(NU, N)                     # 날마다 하나
scale = np.sqrt((NU - 2) / chi)                # 분산을 1로 되돌리는 배율
t = z * scale[:, None]                         # 두 자산에 같은 배율

print(f"{'':10s}{'표준편차':>8s}{'상관':>8s}")
for name, x in (("정규", z), ("t", t)):
    print(f"{name:10s}{x[:, 0].std():8.3f}{np.corrcoef(x.T)[0, 1]:8.3f}")

# 문턱마다 한 자산만 빠진 날과 두 자산이 함께 빠진 날의 비율을 센다.
# 분산은 두 분포 모두 1이라 문턱 k 를 σ 단위로 읽을 수 있다.
print()
print("문턱(σ)   한쪽만 정규  한쪽만 t   둘 다 정규  둘 다 t")
for k in (1.0, 2.0, 3.0, 4.0):
    one_n = (z[:, 0] < -k).mean()
    one_t = (t[:, 0] < -k).mean()
    both_n = ((z[:, 0] < -k) & (z[:, 1] < -k)).mean()
    both_t = ((t[:, 0] < -k) & (t[:, 1] < -k)).mean()
    print(f"-{k:.0f}σ     {one_n:9.4%} {one_t:9.4%}  "
          f"{both_n:9.4%} {both_t:9.4%}")
