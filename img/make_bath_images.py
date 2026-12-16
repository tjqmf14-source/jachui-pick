# -*- coding: utf-8 -*-
"""자취픽 욕실 배수구 편 — 에디토리얼 카드 이미지 2장 생성 (PIL)"""
from PIL import Image, ImageDraw, ImageFont
import random

IVORY = (248, 245, 240)
INK = (28, 30, 33)
INK_SOFT = (90, 93, 98)
ORANGE = (235, 107, 53)
LINE = (215, 205, 190)

W, H = 1200, 800
F = "fonts/"

def font(name, size):
    return ImageFont.truetype(F + name, size)

BLACK = "Pretendard-Black.ttf"
XBOLD = "Pretendard-ExtraBold.ttf"
SEMI = "Pretendard-SemiBold.otf"
MED = "Pretendard-Medium.otf"
REG = "Pretendard-Regular.otf"
LIGHT = "Pretendard-Light.otf"


def grain(img, strength=6):
    px = img.load()
    rnd = random.Random(7)
    for y in range(img.height):
        for x in range(img.width):
            n = rnd.randint(-strength, strength)
            r, g, b = px[x, y][:3]
            px[x, y] = (max(0, min(255, r + n)), max(0, min(255, g + n)), max(0, min(255, b + n)))
    return img


def base():
    img = Image.new("RGB", (W, H), IVORY)
    return img, ImageDraw.Draw(img)


def draw_tracked(d, xy, text, fnt, fill, tracking=0):
    """자간을 살짝 준 텍스트"""
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=fill)
        x += fnt.getlength(ch) + tracking
    return x


# ── 1. 요약 카드 ─────────────────────────────────────────────
img, d = base()
M = 90  # margin

d.text((M, 76), "자취픽", font=font(XBOLD, 26), fill=ORANGE)
d.text((M + font(XBOLD, 26).getlength("자취픽") + 16, 80), "욕실 배수구 편",
       font=font(MED, 24), fill=INK_SOFT)

d.text((M, 132), "냄새는 막고,", font=font(BLACK, 82), fill=INK)
d.text((M, 220), "머리카락은 거르고", font=font(BLACK, 82), fill=INK)

d.text((M, 330), "7천 원 이하, 세 가지로 끝내는 욕실 배수구 정리",
       font=font(REG, 30), fill=INK_SOFT)

d.line([(M, 400), (W - M, 400)], fill=INK, width=2)

rows = [
    ("막기", "코멧 홈 냄새차단 실리콘 배수구 커버 20×20, 2개", "3,800원",
     "뚜껑처럼 덮어 냄새·벌레를 입구에서 끊습니다"),
    ("거르기", "코멧 홈 트랩 거름망 + 스크래퍼", "3,420원",
     "샤워 후 머리카락을 물이 내려가기 전에 잡습니다"),
    ("근본", "코멧 일체형트랩 세면대 배수관 팝업일체형", "6,267원",
     "물이 안 내려간다면, 트랩 자체를 바꾸는 쪽"),
]

y = 430
for label, name, price, desc in rows:
    d.text((M, y + 4), label, font=font(SEMI, 22), fill=ORANGE)
    d.text((M + 88, y), name, font=font(XBOLD, 33), fill=INK)
    pw = font(XBOLD, 33).getlength(price)
    d.text((W - M - pw, y), price, font=font(XBOLD, 33), fill=ORANGE)
    d.text((M + 88, y + 44), desc, font=font(REG, 23), fill=INK_SOFT)
    y += 106
    d.line([(M, y - 18), (W - M, y - 18)], fill=LINE, width=1)

d.text((M, H - 62), "가격은 2026년 12월 16일 쿠팡 기준 · 판매처 사정에 따라 달라질 수 있습니다",
       font=font(REG, 19), fill=INK_SOFT)

grain(img)
img.save("work/jachui-pick/img/bath_summary.png")
print("saved bath_summary.png")

# ── 2. 증상별 가이드 카드 ────────────────────────────────────
img, d = base()

d.text((M, 76), "자취픽", font=font(XBOLD, 26), fill=ORANGE)
d.text((M + font(XBOLD, 26).getlength("자취픽") + 16, 80), "무엇부터 살까",
       font=font(MED, 24), fill=INK_SOFT)

d.text((M, 140), "우리 집 욕실,", font=font(BLACK, 78), fill=INK)
d.text((M, 226), "어디서부터 손대야 할까", font=font(BLACK, 78), fill=INK)
d.text((M, 340), "증상 하나만 골라도 오늘 살 물건이 정해집니다",
       font=font(REG, 28), fill=INK_SOFT)

d.line([(M, 412), (W - M, 412)], fill=INK, width=2)

col_w = (W - M * 2) // 3
cols = [
    ("증상 1", "문 열 때\n올라오는 냄새", "실리콘 커버", "3,800원"),
    ("증상 2", "샤워 끝나고\n쌓이는 머리카락", "트랩 거름망", "3,420원"),
    ("증상 3", "물이 잘\n안 내려갈 때", "일체형 트랩", "6,267원"),
]

for i, (sym, sit, prod, price) in enumerate(cols):
    x = M + col_w * i
    d.text((x, 452), sym, font=font(SEMI, 21), fill=ORANGE)
    yy = 492
    for ln in sit.split("\n"):
        d.text((x, yy), ln, font=font(XBOLD, 38), fill=INK)
        yy += 52
    d.text((x, yy + 26), "→ " + prod, font=font(SEMI, 27), fill=INK_SOFT)
    d.text((x, yy + 70), price, font=font(XBOLD, 34), fill=ORANGE)
    if i < 2:
        d.line([(x + col_w - 34, 448), (x + col_w - 34, yy + 128)], fill=LINE, width=1)

d.text((M, H - 62), "자취픽 · 2026년 12월 16일 쿠팡 판매가 기준",
       font=font(REG, 19), fill=INK_SOFT)

grain(img)
img.save("work/jachui-pick/img/bath_guide.png")
print("saved bath_guide.png")
