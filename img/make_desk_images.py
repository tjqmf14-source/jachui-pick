# -*- coding: utf-8 -*-
"""자취픽 2026-12-18 책상·멀티탭 케이블 정리 편 — 에디토리얼 카드 이미지 2장 생성 (PIL)"""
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


M = 90

# ── 1. 요약 카드 ─────────────────────────────────────────────
img, d = base()

d.text((M, 76), "자취픽", font=font(XBOLD, 26), fill=ORANGE)
d.text((M + font(XBOLD, 26).getlength("자취픽") + 16, 80), "책상 케이블 정리 편",
       font=font(MED, 24), fill=INK_SOFT)

d.text((M, 130), "멀티탭은 숨기고,", font=font(BLACK, 78), fill=INK)
d.text((M, 218), "흐르는 선은 고정한다", font=font(BLACK, 78), fill=INK)

d.text((M, 328), "책상 전선정리, 세 가지로 끝내는 멀티탭·케이블 정리",
       font=font(REG, 30), fill=INK_SOFT)

d.line([(M, 398), (W - M, 398)], fill=INK, width=2)

rows = [
    ("숨기기", "코멧 멀티탭 케이블 정리함", "6~7천 원대",
     "멀티탭과 어댑터를 통째로 넣어 먼지·발걸림까지 줄입니다"),
    ("묶기", "엔더 벨크로 케이블 타이 50개", "3~5천 원대",
     "길게 남은 선을 말아 묶고, 풀었다 다시 묶는 찍찍이입니다"),
    ("고정", "아이앤트 케이블 선정리 클립 30개", "8~9천 원대",
     "책상 옆면과 벽을 따라 선이 지나갈 길을 고정합니다"),
]

y = 422
for label, name, price, desc in rows:
    d.text((M, y + 5), label, font=font(SEMI, 22), fill=ORANGE)
    price_f = font(XBOLD, 30)
    pw = price_f.getlength(price)
    name_f = font(XBOLD, 31)
    max_name_w = (W - M - pw - 28) - (M + 88)
    while name_f.getlength(name) > max_name_w and name_f.size > 20:
        name_f = font(XBOLD, name_f.size - 1)
    d.text((M + 88, y), name, font=name_f, fill=INK)
    d.text((W - M - pw, y), price, font=price_f, fill=ORANGE)
    d.text((M + 88, y + 46), desc, font=font(REG, 23), fill=INK_SOFT)
    y += 100
    d.line([(M, y - 18), (W - M, y - 18)], fill=LINE, width=1)

d.text((M, H - 58), "가격은 시점에 따라 달라집니다 · 실시간 가격·할인은 쿠팡에서 확인",
       font=font(REG, 19), fill=INK_SOFT)

grain(img)
img.save("work/jachui-pick/img/chaek-sang-multitap-cable-jeongri-summary.png")
print("saved summary")

# ── 2. 증상별 가이드 카드 ────────────────────────────────────
img, d = base()

d.text((M, 76), "자취픽", font=font(XBOLD, 26), fill=ORANGE)
d.text((M + font(XBOLD, 26).getlength("자취픽") + 16, 80), "무엇부터 살까",
       font=font(MED, 24), fill=INK_SOFT)

d.text((M, 140), "책상 밑 전선,", font=font(BLACK, 78), fill=INK)
d.text((M, 226), "어디서부터 손대야 할까", font=font(BLACK, 78), fill=INK)
d.text((M, 340), "증상 하나만 골라도 오늘 살 물건이 정해집니다",
       font=font(REG, 28), fill=INK_SOFT)

d.line([(M, 412), (W - M, 412)], fill=INK, width=2)

col_w = (W - M * 2) // 3
cols = [
    ("증상 1", "발에 차는\n멀티탭", "멀티탭 정리함", "6~7천 원대"),
    ("증상 2", "엉킨\n충전선·전원선", "벨크로 타이 50개", "3~5천 원대"),
    ("증상 3", "책상 위로\n흐르는 선", "선정리 클립 30개", "8~9천 원대"),
]

for i, (sym, sit, prod, price) in enumerate(cols):
    x = M + col_w * i
    d.text((x, 452), sym, font=font(SEMI, 21), fill=ORANGE)
    yy = 492
    sit_f = font(XBOLD, 38)
    while max(sit_f.getlength(ln) for ln in sit.split("\n")) > col_w - 24 and sit_f.size > 26:
        sit_f = font(XBOLD, sit_f.size - 1)
    for ln in sit.split("\n"):
        d.text((x, yy), ln, font=sit_f, fill=INK)
        yy += 52
    d.text((x, yy + 26), "→ " + prod, font=font(SEMI, 27), fill=INK_SOFT)
    d.text((x, yy + 72), price, font=font(XBOLD, 32), fill=ORANGE)
    if i < 2:
        d.line([(x + col_w - 34, 448), (x + col_w - 34, yy + 128)], fill=LINE, width=1)

d.text((M, H - 58), "가격은 시점에 따라 달라집니다 · 실시간 가격은 쿠팡에서 확인",
       font=font(REG, 19), fill=INK_SOFT)

grain(img)
img.save("work/jachui-pick/img/chaek-sang-jeonseon-jeongri-guide.png")
print("saved guide")
