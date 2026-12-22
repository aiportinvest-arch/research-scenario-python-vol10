"""가상 자료: 추가만 하는 해시 사슬 장부에 네 가지로 손을 대 본다."""
import copy, hashlib, json

def digest(rec):
    body = {k: v for k, v in rec.items() if k != "hash"}
    text = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode()).hexdigest()

def seal(book, num, prob):
    rec = {"id": num, "p": prob}
    rec["prev"] = book[-1]["hash"] if book else "genesis"
    rec["hash"] = digest(rec)
    book.append(rec)

def verify(book, head=None):
    prev = "genesis"
    for rec in book:
        if rec["prev"] != prev or digest(rec) != rec["hash"]:
            return f"끊김 {rec['id']}번"
        prev = rec["hash"]
    return "머리 다름" if head and prev != head else "정상"

probs = [0.62, 0.35, 0.48, 0.71, 0.20]
book, rebuilt = [], []
for i, p in enumerate(probs, 1):
    seal(book, i, p)
    seal(rebuilt, i, 0.90 if i == 3 else p)
head = book[-1]["hash"]               # 장부 밖에 적어 둔 마지막 해시
edited = copy.deepcopy(book)
edited[2]["p"] = 0.90
fixed = copy.deepcopy(edited)
fixed[2]["hash"] = digest(fixed[2])

for name, b in [("손대지 않음", book), ("3번 확률만 고침", edited),
                ("3번 해시까지 다시", fixed), ("끝 2줄 삭제", book[:-2]),
                ("처음부터 다시 씀", rebuilt)]:
    print(f"{name} | 사슬만: {verify(b)} | 머리 대조: {verify(b, head)}")
