"""가상 자료: 화면 명단 한 벌에서 메뉴와 '이어서 보기'를 만들고 끊긴 링크를 센다."""

# (묶음, 화면 id, 파일 이름) — 설명용으로 지어낸 값
SCREENS = [("오늘", "summary", "summary.html"), ("오늘", "find", "find.html"),
           ("계획", "loan", "loan.html"), ("계획", "retire", "retire.html"),
           ("지도", "map", "shockmap.html"), ("지도", "lab", "lab.html")]
HIDDEN = {"retire"}
NEXT = {"summary": ["find", "lab"], "loan": ["summary", "retire"],
        "lab": ["shockmap", "summary"]}      # shockmap 은 파일 이름(실수)

table = {sid: file for _g, sid, file in SCREENS if sid not in HIDDEN}
menu = {}
for group, sid, _file in SCREENS:
    if sid in table:
        menu.setdefault(group, []).append(sid)
print("전체", len(SCREENS), "· 공개", len(table), "· 메뉴", menu)

for src, targets in NEXT.items():            # 없는 id 는 조용히 빠진다
    print(f"{src} 의 이어서 보기 → {[table[t] for t in targets if t in table]}")

for src, targets in NEXT.items():            # 빠진 것은 따로 센다
    for t in targets:
        if t not in table:
            print(f"  끊긴 링크 {src} → {t}",
                  "(숨긴 화면)" if t in HIDDEN else "(모르는 id)")


print("숨김을 풀면:")                          # 명단 한 줄만 바꿔 본다
for src, targets in NEXT.items():
    before = [t for t in targets if t in table]
    after = [t for t in targets if t in table or t in HIDDEN]
    if before != after:
        print(f"  {src}: {before} → {after}")
files = [f for _g, _s, f in SCREENS]
print("파일 이름 중복:", sorted({f for f in files if files.count(f) > 1}))
