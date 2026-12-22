"""가상 자료: 가정을 범위로 두고 경로마다 뽑을 때와 가운데 값으로 고정할 때를 견준다."""
import numpy as np

SPEC = {                                   # 지어낸 가정 세 개
    "demand": {"beta": [3.0, 2.0]},        # 사건 확률(평균 0.6)
    "slope": {"uniform": [0.10, 0.50]},    # 전달 크기
    "bar": {"uniform": [0.5, 1.5]},        # 움직이는 문턱
}


def draw(rng, spec, n):
    if "beta" in spec:
        return rng.beta(*spec["beta"], n)
    if "uniform" in spec:
        return rng.uniform(*spec["uniform"], n)
    return np.full(n, float(spec["value"]))


def mid(spec):
    if "beta" in spec:
        a, b = spec["beta"]
        return {"value": a / (a + b)}
    return {"value": sum(spec["uniform"]) / 2}


def run(spec, n=200_000, seed=7):
    rng = np.random.default_rng(seed)
    p = {k: draw(rng, v, n) for k, v in spec.items()}
    happened = rng.random(n) < p["demand"]
    pressure = 10 * p["slope"] * happened + rng.normal(0, 1, n)
    moved = pressure > p["bar"] * 2
    return moved.mean(), np.quantile(pressure, [0.1, 0.5, 0.9])


def main():
    fixed = {k: mid(v) for k, v in SPEC.items()}
    for name, spec in (("범위에서 뽑음", SPEC), ("가운데 값 고정", fixed)):
        share, q = run(spec)
        print(f"{name}: 문턱 넘는 비율 {share:.3f} · P10/50/90 "
              + " / ".join(f"{x:+.2f}" for x in q))
    for key in SPEC:                       # 하나만 고정해 보기
        share, _ = run({**SPEC, key: fixed[key]})
        print(f"  {key} 만 고정: {share:.3f}")


if __name__ == "__main__":
    main()
