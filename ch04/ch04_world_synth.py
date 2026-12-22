"""가상 자료: 상태·사건·전이를 따로 적은 작은 세계를 검사하고 판 해시를 낸다."""
import hashlib

STATES = ["port.cost", "shop.price", "bank.rate"]
EVENTS = ["strike.end", "fee.cut"]
EDGES = """\
event:strike.end state:port.cost -8 assumed
state:port.cost state:shop.price 0.3 assumed
event:fee.cut state:shop.price -0.5 assumed
state:shop.price state:bank.rate 1.5 planned"""


def check(edges):
    errors = []
    for src, dst, _coef, _status in (l.split() for l in edges.splitlines()):
        for ref in (src, dst):
            kind, _, name = ref.partition(":")
            if kind not in ("state", "event"):
                errors.append(f"접두어 없음 {ref}")
            elif name not in (STATES if kind == "state" else EVENTS):
                errors.append(f"모르는 id {ref}")
        if dst.startswith("event:"):
            errors.append(f"사건은 결과 자리에 올 수 없음 {dst}")
    return errors


def version(edges):
    text = " ".join(STATES + EVENTS) + "\n" + edges
    return hashlib.sha256(text.encode()).hexdigest()[:12]


print("오류:", check(EDGES), "· 판", version(EDGES))
print("계수 0.3→0.31: 판", version(EDGES.replace(" 0.3 ", " 0.31 ")))
for e in check(EDGES + "\nshop.price event:fee.cut 1 assumed"):
    print("  오류:", e)
used = {l.split()[1].split(":")[1] for l in EDGES.splitlines() if "planned" not in l}
print("계산에 쓰이는 결과 상태:", sorted(used),
      "· 아직 안 쓰임:", sorted(set(STATES) - used))
