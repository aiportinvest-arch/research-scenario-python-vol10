"""가상 자료: 평활 + 문턱 + 방향 관성으로 된 장난감 반응 규칙."""
import numpy as np

def run(rstar_path, rho, cut_th, hike_th, extra, last=0, r0=5.0, verbose=False):
    r, rs, first_cut = r0, r0, None
    for m, rstar in enumerate(rstar_path, 1):
        rs = rho * rs + (1 - rho) * rstar       # 적정금리 신호를 천천히 따라감
        gap = r - rs                            # +면 지금 금리가 높다
        cut = gap > cut_th + extra * (last > 0)
        hike = -gap > hike_th + extra * (last < 0)
        if cut:
            r, last = r - 0.25, -1
            first_cut = first_cut or m
        elif hike:
            r, last = r + 0.25, 1
        if verbose and m <= 8:
            act = "내림" if cut else ("올림" if hike else "유지")
            print(f"  회의 {m}: 신호 {rs:.3f}  차 {gap:+.3f}  {act}  금리 {r:.2f}")
    return first_cut, r

path = [3.5] * 16                               # 가상: 적정금리가 한 번에 낮아짐
print("기본(관성 0.7, 문턱 0.4)")
first, end = run(path, 0.7, 0.4, 0.9, 0.2, verbose=True)
print(f"첫 인하 회의 {first}, 16회 뒤 금리 {end:.2f}")

print()
print("가정 하나씩 바꾸기")
for name, kw in {
    "관성 0.5": dict(rho=0.5),
    "관성 0.9": dict(rho=0.9),
    "인하 문턱 0.7": dict(cut_th=0.7),
    "직전에 올렸음": dict(last=1),
}.items():
    args = dict(rho=0.7, cut_th=0.4, hike_th=0.9, extra=0.2)
    args.update(kw)
    first, end = run(path, **args)
    print(f"  {name:10s} 첫 인하 {first}, 끝 금리 {end:.2f}")

# 신호가 흔들리는 여러 경로: 첫 인하 시점의 분포
rng = np.random.default_rng(3)
firsts = []
for i in range(4000):
    noisy = 4.3 + np.cumsum(rng.normal(0, 0.15, 16))
    firsts.append(run(noisy, 0.7, 0.4, 0.9, 0.2)[0] or 99)
firsts = np.array(firsts)
print()
for k in (4, 8, 16):
    print(f"회의 {k:2d}까지 첫 인하 비율 {np.mean(firsts <= k):.3f}")
print(f"16회 안에 없음 {np.mean(firsts == 99):.3f}")
