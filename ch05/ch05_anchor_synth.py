"""가상 자료: 출발점 숫자 만들기 — 금리 단위 맞추기, 단순 선도, 직전 방향 규칙."""
import numpy as np

def to_bey(discount_pct, days=91):
    """할인수익률(360일 기준)을 채권등가수익률(365일 기준)로 바꾼다."""
    d = discount_pct / 100
    return 365 * d / (360 - days * d) * 100

def forward_3_12(one_year, three_month_bey):
    """1년 금리 = 0.25 x (첫 3개월) + 0.75 x (뒤 9개월) 로 놓고 뒤를 푼다."""
    return (one_year - 0.25 * three_month_bey) / 0.75

def last_direction(month_end, step=0.30):
    """월말값 목록의 3개월 변화가 문턱 이상이면 +1, 이하이면 -1, 아니면 0."""
    change = round(month_end[-1] - month_end[-4], 2)
    return (1 if change >= step else (-1 if change <= -step else 0)), change

bill, one_year = 5.00, 4.60                     # 가상 금리(%)
bey = to_bey(bill)
fwd = forward_3_12(one_year, bey)
print(f"할인수익률 {bill:.2f}% -> 채권등가 {bey:.3f}%")
print(f"3~12개월 내재 금리 {fwd:.3f}%  (변화 {round((fwd - bey) * 100):+d}bp)")

wrong = forward_3_12(one_year, bill)            # 단위를 안 맞춘 경우
print(f"단위를 안 맞추면 변화 {round((wrong - bill) * 100):+d}bp")
print(f"두 계산의 차이 {round(((fwd - bey) - (wrong - bill)) * 100):+d}bp")

print()
for name, series in {
    "내려오는 중": [5.60, 5.55, 5.35, 5.10, 5.00],
    "거의 제자리": [5.05, 5.10, 4.95, 5.02, 5.00],
    "오르는 중": [4.30, 4.45, 4.60, 4.80, 5.00],
}.items():
    direction, change = last_direction(series)
    print(f"{name}: 3개월 변화 {change:+.2f}%p -> 방향 {direction:+d}")

# 만기 일수에 따른 환산 폭
print()
for days in (28, 91, 182):
    print(f"{days:3d}일물 할인 {bill:.2f}% -> 채권등가 {to_bey(bill, days):.3f}%")

grid = np.array([1.0, 3.0, 5.0, 8.0])
print()
print("금리 수준별 환산 차이(bp):", [int(round((to_bey(g) - g) * 100)) for g in grid])
