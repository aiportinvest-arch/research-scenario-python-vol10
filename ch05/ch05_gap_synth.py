"""가상 자료: 빠진 달 메우기, 월 상승률(연율)로 바꾸기, 전년비 되돌리기."""
import numpy as np
import pandas as pd

idx = pd.date_range("2030-01-01", periods=15, freq="MS")
rng = np.random.default_rng(7)
level = pd.Series(100 * np.exp(np.cumsum(rng.normal(0.0025, 0.0015, 15))), index=idx)
full = level.copy()
level.iloc[9] = np.nan                          # 한 달이 발표되지 않았다

filled = level.interpolate(limit_area="inside") # 앞뒤가 있는 구멍만 메운다
print(f"빠진 달 {idx[9]:%Y-%m}: 실제 {full.iloc[9]:.3f} / 메운 값 {filled.iloc[9]:.3f}")

mm = (np.log(filled).diff() * 1200).dropna()    # 월 상승률(연율 %)
print("최근 4개월 연율:", [round(float(v), 2) for v in mm.iloc[-4:]])

hist11 = mm.iloc[-11:].to_numpy()
next_month = 3.0                                # 가상의 다음 달 연율(%)
log_yoy = np.r_[hist11, next_month].mean()      # 12개월 평균 = 로그 전년비
simple = (filled.iloc[-1] / filled.iloc[-12] * np.exp(next_month / 1200) - 1) * 100
print(f"12개월 평균 방식 {log_yoy:.3f}%")
print(f"수준 비율 방식   {simple:.3f}%")
print(f"차이 {abs(simple - log_yoy):.3f}%p")

# 메우지 않고 버리면 어떻게 되나
dropped = level.dropna()
mm_drop = (np.log(dropped).diff() * 1200).dropna()
print()
print(f"메우면 월 상승률 {len(mm)}개, 버리면 {len(mm_drop)}개")
print(f"버렸을 때 가장 큰 값 {mm_drop.max():.2f}% / 메웠을 때 {mm.max():.2f}%")

# 끝이 빈 경우에는 메우지 않는다
tail = full.copy()
tail.iloc[-1] = np.nan
print("끝 달이 빈 채로 남는가:", bool(np.isnan(tail.interpolate(limit_area="inside").iloc[-1])))
