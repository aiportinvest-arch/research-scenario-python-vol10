"""가상 자료: 낱말 검색의 점수 매기기. 점수 값은 설명용으로 새로 정했다."""
PAGES = {   # 이름: (큰 제목, 본문 낱말)
    "대출 계산": ("대출 금리가 오르면 월 상환은 얼마", "금리 상환"),
    "집값과 금리": ("대출 금리 뒤에 집값은 어떻게 움직였나", "지역"),
    "하루 요약": ("오늘 무엇이 움직였나", "시장 금리"),
}


def search(query, usage):
    words, found = query.split(), []
    for name, (title, body) in PAGES.items():
        if not all(w in f"{name} {title} {body}" for w in words):
            continue                                 # 낱말이 모두 있어야 후보
        s = sum(5 * (w in name) + 2 * (w in title) + 1 for w in words)
        found.append((s + 0.1 * usage.get(name, 0), name))
    return sorted(found, key=lambda x: -x[0])


for q, usage in [("금리", {}), ("대출 금리", {}), ("환율", {}),
                 ("금리", {"하루 요약": 100})]:
    hits = search(q, usage)
    print(f"[{q}] {len(hits)}건 · 연 횟수 {usage or '없음'}")
    for s, name in hits:
        print(f"  {s:4.1f}  {name}")


print("조건 비교: 낱말 '모두' 대신 '하나라도'면")
for q in ["대출 금리", "환율 금리"]:
    some = [n for n, (t, b) in PAGES.items()
            if any(w in f"{n} {t} {b}" for w in q.split())]
    print(f"  [{q}] 모두 {len(search(q, {}))}건 · 하나라도 {len(some)}건")
