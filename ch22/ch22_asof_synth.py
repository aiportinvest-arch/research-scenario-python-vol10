"""가상 자료: 달력 채우기, 마지막 관측일, 시작일=100 지수."""
import numpy as np
import pandas as pd

cal = pd.bdate_range("2030-01-01", "2030-01-14")
rng = np.random.default_rng(5)


def series(skip_last, holes=()):
    idx = cal[:len(cal) - skip_last].delete(list(holes))
    return pd.Series(50 * np.exp(rng.normal(0, 0.01, len(idx)).cumsum()), idx)


raw = {"A": series(0), "B": series(1, holes=(3,)), "C": series(4)}
end = raw["A"].index.max()
asof, px = {}, {}
for name, s in raw.items():
    asof[name] = s.index[s.index <= end].max()       # 채우기 전에 먼저 적는다
    filled = s.reindex(cal, method="ffill")
    px[name] = filled / filled.dropna().iloc[0] * 100

table = pd.DataFrame(px).round(2)
table.index = table.index.strftime("%m-%d")
print(table.to_string())
print()
for name, s in raw.items():
    same = int((px[name].diff() == 0).sum())
    late = len(cal[cal > asof[name]])
    print(f"{name}: 마지막 관측 {asof[name]:%m-%d} · 늦은 영업일 {late}"
          f" · 변화 0 으로 보이는 칸 {same}")
print("화면 머리 기준일(A 기준):", f"{end:%Y-%m-%d}")
print("모든 계열이 닿는 날   :", f"{min(asof.values()):%Y-%m-%d}")
