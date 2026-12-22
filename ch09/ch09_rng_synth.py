"""가상 자료: 시드 난수와 '조건부로 뽑기'가 경로를 어긋나게 하는 모습을 작게 본다."""
import numpy as np


def mulberry32(seed):
    a = seed & 0xFFFFFFFF
    def next_u():
        nonlocal a
        a = (a + 0x6D2B79F5) & 0xFFFFFFFF
        t = ((a ^ (a >> 15)) * (1 | a)) & 0xFFFFFFFF
        t = ((t + ((t ^ (t >> 7)) * (61 | t))) ^ t) & 0xFFFFFFFF
        return (t ^ (t >> 14)) / 4294967296
    return next_u


def run(threshold, always_draw, n=1000, seed=7):
    """경로마다 충격 하나를 뽑고, 충격이 문턱을 넘으면 동전을 한 번 더 던진다."""
    u = mulberry32(seed)
    shocks = []
    for _ in range(n):
        x = u()
        shocks.append(x)
        if always_draw:
            u()                      # 쓰든 안 쓰든 뽑는다
        elif x > threshold:
            u()                      # 조건이 맞을 때만 뽑는다
    return np.array(shocks)


a, b = mulberry32(7), mulberry32(7)
print("같은 시드, 앞 3개:", [round(a(), 4) for _ in range(3)])
print("다시 만들어도  :", [round(b(), 4) for _ in range(3)])

for always in (False, True):
    base = run(0.90, always)
    moved = run(0.80, always)        # 가정(문턱) 하나만 바꾼다
    same = int(np.sum(base == moved))
    first = int(np.argmax(base != moved)) if same < len(base) else None
    name = "항상 뽑기  " if always else "조건부 뽑기"
    print(f"{name}: 같은 충격을 받은 경로 {same}/1000, 처음 어긋난 경로 {first}")
