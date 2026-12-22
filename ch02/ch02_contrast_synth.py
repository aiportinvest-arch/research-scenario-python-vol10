"""가상 자료: 글자색과 바탕색의 명암비. 색 값은 지어낸 것이다."""


def luminance(color):
    v = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def contrast(a, b):
    hi, lo = sorted([luminance(a), luminance(b)], reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def mix(fg, bg, alpha):                      # 반투명 색을 바탕에 얹은 결과
    return "#" + "".join(
        f"{round(int(fg[i:i+2], 16) * alpha + int(bg[i:i+2], 16) * (1 - alpha)):02x}"
        for i in (1, 3, 5))


BG, TEXT = "#101820", {"본문": "#e8ecf2", "보조": "#8f98a8", "흐림": "#56606e"}
card = mix("#ffffff", BG, 0.08)
for name, color in TEXT.items():
    print(f"{name} {color}: 바탕 {contrast(color, BG):5.2f} · "
          f"카드 {card} {contrast(color, card):5.2f}")


print("흐림 색을 본문 색 쪽으로 섞어 4.5 를 처음 넘는 비율 찾기")
for target in (BG, card):
    for step in range(0, 101, 5):
        color = mix(TEXT["본문"], TEXT["흐림"], step / 100)
        if contrast(color, target) >= 4.5:
            print(f"  바탕 {target}: {step}% → {color} {contrast(color, target):.2f}")
            break
