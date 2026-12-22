"""가상 자료: 설명 문자열의 내부 이름을 바꿀 때 규칙 순서가 결과를 바꾼다."""
import re

RULES = [   # 좁은 규칙이 앞, 넓은 규칙이 뒤. 폴더·파일·업체 이름은 지어낸 것
    (r"vault/raw/acme_close\.bin", "market index closes"),
    (r"vault/raw/macro_\*\.tbl", "public macro statistics"),
    (r"vault[^\"'·()\s]*", "data store"),
    (r"\bAcme\b", "market data"),
]
TEXT = "vault/raw/acme_close.bin (Acme) · vault/raw/macro_*.tbl · level 123.4"


def sanitize(text, rules):
    for pattern, repl in rules:
        text = re.sub(pattern, repl, text)
    return text


for name, rules in (("좁은 것 먼저", RULES), ("넓은 것 먼저", [RULES[2]] + RULES[:2] + RULES[3:])):
    out = sanitize(TEXT, rules)
    print(f"{name}: {out}")
    print("  두 번 적용해도 같음:", sanitize(out, rules) == out,
          "· 남은 내부 이름:", [w for w in ("vault", "Acme") if w in out])


BAD = [(r"\bdata\b", "public data")]         # 바꾼 말이 다시 걸리는 규칙
once = sanitize("market data", BAD)
print("다시 걸리는 규칙: 한 번", repr(once), "· 두 번", repr(sanitize(once, BAD)))
tail = [(r"(?<!public )\bdata\b", "public data")]
print("앞을 살피게 고치면: 두 번", repr(sanitize(sanitize("market data", tail), tail)))
