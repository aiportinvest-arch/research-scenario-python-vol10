"""가상 자료: 기준값 비교, 결정론 확인, ?v= 도장 검사의 최소 모형."""
import hashlib
import math
import numpy as np


def model(seed, rate, paths=2000):
    rng = np.random.default_rng(seed)
    end = rate + rng.normal(0, 0.5, paths)
    return {"p_low": float(np.mean(end < 3.0)),
            "q": [float(v) for v in np.quantile(end, [0.1, 0.5, 0.9])],
            "label": f"{np.median(end):.2f}%"}


def diff(got, want, path="", out=None):
    out = [] if out is None else out
    if isinstance(want, float):
        if not math.isclose(got, want, rel_tol=1e-9, abs_tol=1e-9):
            out.append(f"{path}: {got:.6f} != {want:.6f}")
    elif isinstance(want, (list, dict)):
        keys = range(len(want)) if isinstance(want, list) else want
        for k in keys:
            diff(got[k], want[k], f"{path}.{k}", out)
    elif got != want:
        out.append(f"{path}: {got} != {want}")
    return out


golden = model(seed=1, rate=3.6)
for name, run in (("같은 코드·같은 입력", model(1, 3.6)),
                  ("시드만 바꿈", model(2, 3.6)),
                  ("입력 금리 +1bp", model(1, 3.61))):
    d = diff(run, golden)
    print(f"{name}: 다른 곳 {len(d)}")
    for line in d[:2]:
        print("   ", line)


def stamp(text):
    return hashlib.sha256(text.encode()).hexdigest()[:8]


asset = "function f(x){return x*2}"
page = f'<script src="assets/a.js?v={stamp(asset)}"></script>'
for name, now in (("자산 그대로", asset), ("자산만 고침", asset + " ")):
    tag = page.split("?v=")[1][:8]
    print(f"도장 {name}: html {tag} 파일 {stamp(now)}",
          "일치" if tag == stamp(now) else "불일치")
