"""가상 자료: 주소 > 사이트 설정 > 저장값 > 기본값 순서와, 빈 낱말이 물러서는 곳."""


def lang_theme(query, cfg, stored):
    lang = query.get("lang") or cfg.get("lang") or stored.get("lang") or "ko"
    theme = query.get("theme") or stored.get("theme") or "dark"
    return lang, theme, "kr" if lang == "ko" else "us"


for name, q, cfg, st in [
        ("처음 방문", {}, {}, {}),
        ("저장값만", {}, {}, {"lang": "es", "theme": "light"}),
        ("언어 폴더", {}, {"lang": "en"}, {"lang": "es"}),
        ("주소가 우선", {"lang": "ko"}, {"lang": "en"}, {}),
        ("값 없는 주소", {"lang": ""}, {"lang": "en"}, {})]:
    print(name, "→ 언어/밝기/지역:", "/".join(lang_theme(q, cfg, st)))

row = {"ko": "밝게", "en": "Light"}          # 스페인어 칸이 빈 가상 낱말
print("낱말표 방식(한국어로 물러섬):", row.get("es") or row.get("ko"))
print("화면 안 방식(영어로 물러섬):", row.get("es") or row.get("en"))


def reduced(query, stored, os_reduce):       # 셋 중 하나만 참이면 줄임
    return (query.get("motion") == "off" or stored.get("motion") == "off"
            or os_reduce)


for name, q, st, os_reduce in [("모두 없음", {}, {}, False),
                               ("주소 motion=off", {"motion": "off"}, {}, False),
                               ("저장 on + 운영체제 줄이기", {}, {"motion": "on"}, True)]:
    print(name, "→ 움직임", "줄임" if reduced(q, st, os_reduce) else "켬")
