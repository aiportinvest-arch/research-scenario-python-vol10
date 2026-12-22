"""가상 자료: 붙여 넣은 '종목 금액' 줄을 읽어 금액과 자산 키로 바꾼다."""
import math
import re

BOOK = {"ALFA": ("알파전자", "000001"), "BETA": ("베타화학", "000002"),
        "ZETA": ("지수형 100", "000003"), "COINA": ("가상코인A", "")}
ALIAS = {"알파": "ALFA", "코인a": "COINA"}
UNIT = [("억", 1e8), ("만", 1e4), ("k", 1e3), ("K", 1e3),
        ("m", 1e6), ("M", 1e6)]


def norm(s):
    return re.sub(r"\s+", "", s.strip().lower())


def amount(t):
    t = re.sub(r"[,\s$₩원]", "", t)
    mul = 1.0
    for suffix, m in UNIT:
        if t.endswith(suffix):
            mul, t = m, t[:-len(suffix)]
            break
    num = re.match(r"[+-]?(\d+(\.\d*)?|\.\d+)", t)
    return float(num.group()) * mul if num else math.nan


def find(q):
    s = norm(q)
    if not s:
        return None
    for key, (name, code) in BOOK.items():
        n = norm(name)
        if key.lower() == s or code == s or n == s or (len(s) >= 2 and s in n):
            return key
    return ALIAS.get(s)


def parse(text):
    rows = []
    for line in filter(None, (x.strip() for x in text.split("\n"))):
        p = [x for x in re.split(r"[\t,;]+|\s+", line) if x]
        if len(p) < 2:
            continue
        v, name = amount(p[-1]), " ".join(p[:-1])
        if not math.isnan(v) and v > 0:
            rows.append((name, v, find(name)))
    return rows


TEXT = """알파 3000만
지수형 100 1.5억
000002 250k
전자 10만
처음보는종목 500만
베타화학
코인A, 2,000,000
ZETA 40,000"""

print("입력에서 읽은 줄")
for name, v, key in parse(TEXT):
    print(f"  {name:<8} {v:>12,.0f}  → {key or '대용 필요'}")
print("금액만 따로:", [amount(x) for x in ("1.5억", "25k", "$40,000", "abc")])
