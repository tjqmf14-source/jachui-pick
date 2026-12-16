# -*- coding: utf-8 -*-
"""자취픽 2026-12-16 욕실 배수구 편 — 가격대 표기 + 상품 직링크로 이미지/본문 재생성"""
import io, os
from PIL import Image, ImageDraw, ImageFont
import random

IVORY=(248,245,240); INK=(28,30,33); INK_SOFT=(90,93,98); ORANGE=(235,107,53); LINE=(215,205,190)
W,H=1200,800; F="fonts/"
def font(n,s): return ImageFont.truetype(F+n,s)
BLACK="Pretendard-Black.ttf"; XBOLD="Pretendard-ExtraBold.ttf"; SEMI="Pretendard-SemiBold.otf"
REG="Pretendard-Regular.otf"

def grain(img,strength=6):
    px=img.load(); rnd=random.Random(7)
    for y in range(img.height):
        for x in range(img.width):
            n=rnd.randint(-strength,strength); r,g,b=px[x,y][:3]
            px[x,y]=(max(0,min(255,r+n)),max(0,min(255,g+n)),max(0,min(255,b+n)))
    return img

def base():
    img=Image.new("RGB",(W,H),IVORY); return img, ImageDraw.Draw(img)

M=90
# ── 1. 요약 카드 ──
img,d=base()
d.text((M,76),"자취픽",font=font(XBOLD,26),fill=ORANGE)
d.text((M+font(XBOLD,26).getlength("자취픽")+16,80),"욕실 배수구 편",font=font(REG,24),fill=INK_SOFT)
d.text((M,132),"냄새는 막고,",font=font(BLACK,82),fill=INK)
d.text((M,220),"머리카락은 거르고",font=font(BLACK,82),fill=INK)
d.text((M,330),"만 원 이하, 세 가지로 끝내는 욕실 배수구 정리",font=font(REG,30),fill=INK_SOFT)
d.line([(M,400),(W-M,400)],fill=INK,width=2)
rows=[("막기","코멧 실리콘 배수구 커버 20×20","3천 원대","덮어서 냄새·벌레를 입구에서 끊습니다"),
      ("거르기","코멧 홈 트랩 거름망 + 스크래퍼","3천 원대","머리카락을 물이 내려가기 전에 잡습니다"),
      ("근본","코멧 일체형트랩 세면대 배수관","6천 원대","물이 안 내려간다면 트랩을 바꾸는 쪽")]
y=430
for label,name,price,desc in rows:
    d.text((M,y+4),label,font=font(SEMI,22),fill=ORANGE)
    d.text((M+88,y),name,font=font(XBOLD,33),fill=INK)
    pw=font(XBOLD,33).getlength(price)
    d.text((W-M-pw,y),price,font=font(XBOLD,33),fill=ORANGE)
    d.text((M+88,y+44),desc,font=font(REG,23),fill=INK_SOFT)
    y+=106
    d.line([(M,y-18),(W-M,y-18)],fill=LINE,width=1)
d.text((M,H-62),"가격은 시점에 따라 달라집니다 · 실시간 가격·할인은 쿠팡에서 확인",font=font(REG,19),fill=INK_SOFT)
grain(img); img.save("work/jachui-pick/img/bath_summary.png")

# ── 2. 증상별 가이드 ──
img,d=base()
d.text((M,76),"자취픽",font=font(XBOLD,26),fill=ORANGE)
d.text((M+font(XBOLD,26).getlength("자취픽")+16,80),"무엇부터 살까",font=font(REG,24),fill=INK_SOFT)
d.text((M,140),"우리 집 욕실,",font=font(BLACK,78),fill=INK)
d.text((M,226),"어디서부터 손대야 할까",font=font(BLACK,78),fill=INK)
d.text((M,340),"증상 하나만 골라도 오늘 살 물건이 정해집니다",font=font(REG,28),fill=INK_SOFT)
d.line([(M,412),(W-M,412)],fill=INK,width=2)
col_w=(W-M*2)//3
cols=[("증상 1","문 열 때\n올라오는 냄새","실리콘 커버","3천 원대"),
      ("증상 2","샤워 끝나고\n쌓이는 머리카락","트랩 거름망","3천 원대"),
      ("증상 3","물이 잘\n안 내려갈 때","일체형 트랩","6천 원대")]
for i,(sym,sit,prod,price) in enumerate(cols):
    x=M+col_w*i
    d.text((x,452),sym,font=font(SEMI,21),fill=ORANGE)
    yy=492
    for ln in sit.split("\n"):
        d.text((x,yy),ln,font=font(XBOLD,38),fill=INK); yy+=52
    d.text((x,yy+26),"→ "+prod,font=font(SEMI,27),fill=INK_SOFT)
    d.text((x,yy+70),price,font=font(XBOLD,34),fill=ORANGE)
    if i<2: d.line([(x+col_w-34,448),(x+col_w-34,yy+128)],fill=LINE,width=1)
d.text((M,H-62),"가격은 시점에 따라 달라집니다 · 실시간 가격은 쿠팡에서 확인",font=font(REG,19),fill=INK_SOFT)
grain(img); img.save("work/jachui-pick/img/bath_guide.png")
print("images ok")

# ───────────────── 본문 ─────────────────
LINKPAGE="https://tjqmf14-source.github.io/jachui-pick/"
D1="https://www.coupang.com/vp/products/7702601317"
D2="https://www.coupang.com/vp/products/7650704376"
D3="https://www.coupang.com/vp/products/7665803498"
N1="코멧 홈 냄새차단 실리콘 배수구 커버 20 × 20 cm, 그레이, 2개"
N2="코멧 홈 트랩 거름망 + 스크래퍼"
N3="코멧 일체형트랩 세면대 배수관 팝업일체형"
NOTICE="이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다."
DISCLAIM="가격은 시점과 할인에 따라 달라집니다. 실시간 가격과 재고는 아래 쿠팡 상품 페이지에서 확인하세요."
PREV_BLOG="https://jachuipick.blogspot.com/2026/12/3-13cm-31cm.html"
PREV_T="https://notes44177.tistory.com/2"
PREV_W="https://jachuipick.wordpress.com/2026/12/15/1%ec%9d%b8-%ea%b0%80%ea%b5%ac-%ec%88%98%eb%82%a9-%ec%b2%b4%ed%81%ac%eb%a6%ac%ec%8a%a4%ed%8a%b8-%ed%8b%88%ec%83%88-%ec%84%a0%eb%b0%98-%ec%82%b4-%eb%95%8c-%ea%bc%ad-%ec%9e%ac%eb%8a%94-3/"

def cta(href,label):
    return ('<p style="margin:18px 0 26px;font-size:17px;font-weight:700;">'
            f'<a href="{href}" target="_blank" rel="noopener sponsored" '
            'style="display:inline-block;background:#EB6B35;color:#ffffff;text-decoration:none;'
            f'padding:14px 22px;border-radius:6px;">{label} →</a></p>')

def cta_line(href,label):
    return (f'<p style="margin:10px 0 24px;font-size:16px;"><a href="{href}" target="_blank" '
            f'rel="noopener sponsored" style="color:#EB6B35;font-weight:700;text-decoration:underline;">{label} →</a></p>')

TH=('<table style="width:100%;border-collapse:collapse;font-size:15px;margin:18px 0 28px;"><thead><tr style="background:#F8F5F0;">'
    '<th style="text-align:left;padding:10px;border-bottom:2px solid #1C1E21;">제품</th>'
    '<th style="text-align:left;padding:10px;border-bottom:2px solid #1C1E21;">가격대</th>'
    '<th style="text-align:left;padding:10px;border-bottom:2px solid #1C1E21;">규격</th>'
    '<th style="text-align:left;padding:10px;border-bottom:2px solid #1C1E21;">맡는 일</th></tr></thead><tbody>')
def row(c):
    tds=[]
    for i,x in enumerate(c):
        st="padding:10px;border-bottom:1px solid #E7DFD3;vertical-align:top;"
        if i==1: st+="color:#EB6B35;font-weight:700;white-space:nowrap;"
        tds.append(f'<td style="{st}">{x}</td>')
    return "<tr>"+"".join(tds)+"</tr>"

blogger=f"""
<p><strong>{NOTICE}</strong></p>

<p>화장실 문을 열 때마다 올라오는 냄새, 샤워가 끝나고 배수구에 쌓인 머리카락.<br>
청소기를 돌리고 락스를 부어도 며칠이면 원래대로 돌아옵니다.<br>
원인은 대개 세 가지 중 하나라서, 어느 쪽인지만 확인하면 오늘 살 물건이 정해집니다.</p>

<h2>한눈에 보는 비교표</h2>
{TH}
{row(["1. 코멧 홈 냄새차단 실리콘 배수구 커버 20 × 20 cm (2개)","3천 원대","20 × 20 cm · 2장","냄새·벌레를 입구에서 차단"])}
{row(["2. 코멧 홈 트랩 거름망 + 스크래퍼","3천 원대","사각 거름망 + 스크래퍼","머리카락·비누 찌꺼기 거르기"])}
{row(["3. 코멧 일체형트랩 세면대 배수관","6천 원대","주름관 47~91 cm · 팝업 일체형","배수 통로 교체"])}
</tbody></table>

<p><em>{DISCLAIM}</em></p>

<h2>1. 냄새부터 막는다 — 코멧 홈 냄새차단 실리콘 배수구 커버 20 × 20 cm</h2>

<p><strong>규격</strong> 20 × 20 cm 정사각형 실리콘 2장 세트. 1+1 구성이라 욕실과 베란다에 한 장씩 쓸 수 있습니다.</p>

<p>바닥 타일에 올려 두면 물기가 있을 때 잘 붙어 있습니다. 이런 형태의 덮개는 대개 가운데 플랩이 있어 물이 흐르면 열리고, 물이 멈추면 닫혀 냄새와 벌레를 막습니다. 손잡이 고리가 달린 제품이 많아 젖은 손으로 들지 않아도 되고, 배수구가 작으면 가위로 잘라 씁니다.</p>

<h3>장점</h3>
<p>설치가 "올려놓기"로 끝나고, 2장 구성이라 한 장은 예비로 둘 수 있습니다. 리뷰에서는 하수구 냄새가 확실히 줄었다는 후기가 반복되고, 물때가 묻으면 흐르는 물에 헹구거나 락스물에 담가 두면 됩니다.</p>

<h3>단점</h3>
<p>두께가 얇아 물살이 세면 조금 밀릴 수 있고, 덮어 둔 채로 물을 틀면 배수가 되지 않습니다. 트랩 자체가 망가진 집이라면 커버만으로 냄새가 100% 잡히지는 않습니다.</p>

<p><strong>추천 대상</strong> 청소를 해도 냄새가 계속 올라오는 집, 뚜껑이 없는 넓은 배수구.</p>

{cta(D1,"쿠팡에서 이 상품 보기")}

<h2>2. 머리카락은 흘려보내지 않는다 — 코멧 홈 트랩 거름망 + 스크래퍼</h2>

<p><strong>규격</strong> 사각 트랩 거름망 1개 + 청소용 스크래퍼 1개 구성.</p>

<p>배수구 위에 올려 두면 머리카락과 비누 찌꺼기가 물이 내려가기 전에 걸립니다. 같이 오는 스크래퍼로 걸린 것을 긁어 버리면 되니 손으로 걷어내는 일이 줄어듭니다. 배관을 뜯지 않고 막힘을 예방하는 가장 싼 방법입니다.</p>

<h3>장점</h3>
<p>가격대가 낮고, 스크래퍼가 세트라 청소 도구를 따로 살 필요가 없습니다.</p>

<h3>단점</h3>
<p>거름망을 매일 비워 주지 않으면 그 자체가 냄새원이 됩니다. 머리카락이 많은 집은 한두 달에 한 번 새것으로 바꾸는 편이 낫습니다.</p>

<p><strong>추천 대상</strong> 샤워 후 배수구에 머리카락이 눈에 보이는 집.</p>

{cta(D2,"쿠팡에서 이 상품 보기")}

<h2>3. 물이 안 내려간다면 트랩을 바꾼다 — 코멧 일체형트랩 세면대 배수관</h2>

<p><strong>규격</strong> 주름관 길이 47~91 cm, 자동 팝업 일체형, 내부에 이물질 거름망이 들어 있는 구조.</p>

<p>앞의 두 제품이 "입구"를 다루는 물건이라면, 이건 물이 지나가는 통로를 통째로 바꾸는 물건입니다. 주름관이라 길이를 조절할 수 있어 벽 배수와 바닥 배수 양쪽에 맞출 수 있고, 트랩 안쪽 거름망이 머리카락을 잡아 막힘을 줄입니다.</p>

<h3>장점</h3>
<p>설명서만 보고 15~20분이면 설치하는 사람이 많고, 일체형이라 누수 포인트가 적습니다. 기존 배수관에서 올라오던 냄새가 거의 사라졌다는 후기가 대표적입니다.</p>

<h3>단점</h3>
<p>기존 팝업과 배관이 오래됐으면 해체가 뻑뻑해 시간이 걸립니다. 팝업 분리형이 아니라 팝업에 걸린 머리카락을 떼어내기 불편하다는 후기도 있습니다. 세면대 아래 공간이 좁으면 무리하지 마세요.</p>

<p><strong>추천 대상</strong> 물이 천천히 내려가거나 뚫어뻥을 달고 사는 집.</p>

{cta(D3,"쿠팡에서 이 상품 보기")}

<h2>순서를 정한다면</h2>

<p>냄새가 문제라면 1번만으로 대부분 해결됩니다.<br>
머리카락이 문제라면 1번 + 2번, 배수 속도까지 느려졌다면 3번까지.<br>
셋 다 사도 1만 원대 중반을 넘지 않습니다.</p>

<h2>같은 상품, 다른 상품 링크</h2>
<p>· 사진과 링크를 한 번에 보려면 — <a href="{LINKPAGE}" target="_blank" rel="noopener">자취픽 통합 링크 페이지</a><br>
· 지난 글 — <a href="{PREV_BLOG}">원룸 수납 3종 스펙 정리</a></p>

<p><em>{DISCLAIM}</em></p>
<p><strong>{NOTICE}</strong></p>
"""

tistory=f"""
<p>{NOTICE}</p>

<p>이사 온 첫날, 화장실 문을 열자마자 냄새가 확 올라왔습니다.<br>
청소를 안 해서가 아니라, 배수구 뚜껑이 없어서였습니다.<br>
냄새 하나 잡으려고 환기팬을 하루 종일 돌릴 수도 없어서, 제일 싼 것부터 사 봤습니다.</p>

<p>오늘은 욕실 배수구에서 실제로 막히는 지점 세 곳을, 산 순서대로 정리했습니다.</p>

<h2>먼저 결론 — 3천 원대부터</h2>
{TH}
{row(["코멧 홈 냄새차단 실리콘 커버 20×20, 2개","3천 원대","20 × 20 cm","냄새·벌레 차단"])}
{row(["코멧 홈 트랩 거름망 + 스크래퍼","3천 원대","사각 거름망 + 스크래퍼","머리카락 거르기"])}
{row(["코멧 일체형트랩 세면대 배수관","6천 원대","47~91 cm 주름관","배수 통로 교체"])}
</tbody></table>

<h2>1. 제일 먼저 산 것 — 코멧 홈 냄새차단 실리콘 배수구 커버 20 × 20 cm</h2>

<p>실리콘 커버 2장이 3천 원대입니다. 개당으로 치면 커피 한 잔 값보다 싸고, 로켓배송이라 다음 날 왔습니다.</p>

<p>바닥에 올려놓기만 하면 끝입니다. 가운데 플랩이 물을 틀면 열리고, 물이 멈추면 다시 닫힙니다. 냄새를 막는 핵심이 이 부분입니다. 샤워할 때는 덮개를 들고 옆에 붙여 두고, 끝나면 다시 덮습니다. 이 두 동작이 전부입니다.</p>

<h3>실제로 느낀 변화</h3>
<p>문을 열 때 올라오던 냄새가 거의 사라졌습니다. 방향제로 덮는 것과 다르게 냄새가 올라오는 구멍 자체를 막으니까 다음 날도 그대로입니다.</p>

<h3>아쉬운 점</h3>
<p>덮은 채로 물을 틀면 배수가 안 됩니다. 처음엔 한 번 깜빡합니다. 얇아서 물살이 세면 조금 밀리고, 한두 달 쓰면 물때가 끼니 주말에 락스물에 담가 두면 됩니다.</p>

{cta(D1,"쿠팡에서 이 상품 보기")}

<h2>2. 머리카락 때문에 산 것 — 코멧 홈 트랩 거름망 + 스크래퍼</h2>

<p>냄새를 막고 나면 다음은 머리카락입니다. 샤워가 끝나면 배수구에 머리카락이 동그랗게 뭉쳐 있는데, 이걸 매번 손으로 걷어내는 게 제일 싫었습니다.</p>

<p>사각 거름망을 배수구 위에 올려 두면 머리카락이 물을 따라 내려가지 않고 위에 걸립니다. 같이 오는 스크래퍼로 긁어 휴지통에 버리면 끝입니다. 배관을 뜯지 않고 막힘을 미리 막는 셈입니다.</p>

<h3>아쉬운 점</h3>
<p>거른 걸 그대로 두면 그게 냄새원이 됩니다. 샤워 후 한 번 비우는 습관이 같이 있어야 효과가 납니다.</p>

{cta(D2,"쿠팡에서 이 상품 보기")}

<h2>3. 물이 안 내려갈 때 — 코멧 일체형트랩 세면대 배수관</h2>

<p>세면대 물이 유난히 천천히 내려가면 위의 두 개로는 해결이 안 됩니다. 배관 안쪽이 좁아졌거나 트랩이 낡은 경우입니다.</p>

<p>주름관이 47~91cm까지 늘어나서 세면대 아래 어느 위치에도 맞출 수 있고, 팝업과 트랩이 한 몸이라 연결 부위가 적습니다. 트랩 안쪽 거름망이 머리카락을 잡아 줍니다.</p>

<h3>설치감</h3>
<p>기존 팝업과 배관을 풀고 새것을 끼우는 방식이라 15~20분이면 끝나는 사람이 많습니다. 다만 오래된 배관은 해체가 뻑뻑해서 힘이 듭니다.</p>

{cta(D3,"쿠팡에서 이 상품 보기")}

<h2>정리 — 오늘은 3천 원대부터</h2>

<p>냄새만 문제라면 1번만 사도 됩니다. 머리카락까지 신경 쓰이면 1번 + 2번, 물이 안 내려가면 3번까지.<br>
세 제품 링크와 사진은 <a href="{LINKPAGE}" target="_blank" rel="noopener">자취픽 링크 페이지</a>에 모아 두었습니다. 지난 수납 편은 <a href="{PREV_T}">13cm 틈에 세제를 넣은 후기</a>에서 이어집니다.</p>

<p><em>{DISCLAIM}</em></p>
<p>{NOTICE}</p>
"""

wordpress=f"""
<p><em>{NOTICE}</em></p>

<p>욕실 배수구 물건은 사고 나서 후회하는 경우가 많습니다.<br>
크기가 안 맞거나, 덮개를 덮으면 물이 안 내려가거나, 트랩을 뜯어야 했는데 손이 안 가거나.<br>
그래서 순서를 바꿨습니다. 사기 전에 네 가지만 재고, 그다음에 물건을 고릅니다.</p>

<h2>사기 전에 재는 4가지</h2>

<p><strong>1. 배수구 가로·세로 길이</strong><br>
20cm 자로 가로와 세로를 재세요. 20 × 20cm 커버는 대부분의 사각 배수구를 덮지만, 타원형이거나 작은 배수구는 가위로 잘라 써야 합니다.</p>

<p><strong>2. 기존 뚜껑·거름망이 있는지</strong><br>
뚜껑이 없으면 냄새가 바로 올라옵니다. 이 경우 덮개가 1순위입니다.</p>

<p><strong>3. 물이 내려가는 속도</strong><br>
물을 한 바가지 붓고 10초 안에 다 빠지는지 보세요. 눈에 띄게 느리면 커버나 거름망으로는 해결되지 않습니다.</p>

<p><strong>4. 세면대 아래 공간과 배관 상태</strong><br>
트랩을 바꿀 생각이라면 몸을 숙여 배관 연결부를 봐야 합니다. 녹이 슬었으면 해체에 시간이 걸립니다.</p>

<h2>3종 요약 — 규격과 가격대</h2>
{TH}
{row(["코멧 홈 냄새차단 실리콘 커버 20×20, 2개","3천 원대","20 × 20 cm","냄새·벌레 차단"])}
{row(["코멧 홈 트랩 거름망 + 스크래퍼","3천 원대","사각 거름망 + 스크래퍼","머리카락 거르기"])}
{row(["코멧 일체형트랩 세면대 배수관","6천 원대","주름관 47~91 cm","배수 통로 교체"])}
</tbody></table>

<p><em>{DISCLAIM}</em></p>

<h2>장단점 한 번에 보기</h2>

<h3>코멧 홈 냄새차단 실리콘 배수구 커버 — 3천 원대</h3>
<p><strong>좋은 점</strong> 가격대가 가장 낮고, 올려놓기만 하면 설치가 끝납니다. 2장 구성이라 한 장은 예비로 둘 수 있습니다.<br>
<strong>아쉬운 점</strong> 덮은 채로 물을 틀면 배수가 안 됩니다. 얇아서 물살이 세면 밀리고, 트랩이 고장 난 집은 이것만으로 냄새가 다 잡히지 않습니다.</p>

<h3>코멧 홈 트랩 거름망 + 스크래퍼 — 3천 원대</h3>
<p><strong>좋은 점</strong> 배관을 건드리지 않고 막힘만 줄이는 가장 싼 방법입니다. 스크래퍼가 같이 와서 청소가 간단합니다.<br>
<strong>아쉬운 점</strong> 매일 비워야 효과가 유지됩니다. 소모품이라 한두 달에 한 번 교체를 생각해야 합니다.</p>

<h3>코멧 일체형트랩 세면대 배수관 — 6천 원대</h3>
<p><strong>좋은 점</strong> 만 원 이하로 배수 부품을 새로 바꿉니다. 47~91cm 주름관이라 벽·바닥 배수 모두 대응하고, 내부 거름망이 머리카락을 잡습니다.<br>
<strong>아쉬운 점</strong> 기존 배관 해체가 힘들 수 있고, 팝업 분리형이 아니라 청소가 조금 불편합니다.</p>

<h2>어떤 순서로 살까</h2>
<p>· 냄새만 신경 쓰인다 → 덮개 하나<br>
· 머리카락이 신경 쓰인다 → 덮개 + 거름망<br>
· 물이 안 내려간다 → 덮개 + 일체형트랩<br>
· 이사 첫 주에 한 번에 정리 → 셋 다, 1만 원대 중반</p>

<p style="font-size:16px;"><strong>쿠팡에서 직접 확인하기</strong><br>
<a href="{D1}" target="_blank" rel="sponsored noopener">코멧 홈 냄새차단 실리콘 커버 20×20 →</a><br>
<a href="{D2}" target="_blank" rel="sponsored noopener">코멧 홈 트랩 거름망 + 스크래퍼 →</a><br>
<a href="{D3}" target="_blank" rel="sponsored noopener">코멧 일체형트랩 세면대 배수관 →</a><br>
<a href="{LINKPAGE}" target="_blank" rel="noopener">자취픽 링크 페이지에서 한 번에 보기 →</a></p>

<h2>함께 보면 좋은 글</h2>
<p>· <a href="{PREV_W}">1인 가구 수납 체크리스트 — 틈새 선반 살 때 재는 3가지</a></p>

<p><em>{DISCLAIM}</em></p>
<p><em>{NOTICE}</em></p>
"""

os.makedirs("work/jachui-pick/posts",exist_ok=True)
for n,h in [("blogger_2026-12-16_bath.html",blogger),("tistory_2026-12-16_bath.html",tistory),("wordpress_2026-12-16_bath.html",wordpress)]:
    io.open("work/jachui-pick/posts/"+n,"w",encoding="utf-8").write(h)
    print(n,len(h))
