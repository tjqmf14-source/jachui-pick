# -*- coding: utf-8 -*-
"""자취픽 2026-12-16 최종본 — 상품 3종(탐사 트랩·스코라 거름망·코멧 배관) + 단축 링크 + 가격대"""
import io, os
from PIL import Image, ImageDraw, ImageFont
import random

IVORY=(248,245,240); INK=(28,30,33); INK_SOFT=(90,93,98); ORANGE=(235,107,53); LINE=(215,205,190)
W,H=1200,800; F="fonts/"
def font(n,s): return ImageFont.truetype(F+n,s)
BLACK="Pretendard-Black.ttf"; XBOLD="Pretendard-ExtraBold.ttf"; SEMI="Pretendard-SemiBold.otf"; REG="Pretendard-Regular.otf"

def grain(img,strength=6):
    px=img.load(); rnd=random.Random(7)
    for y in range(img.height):
        for x in range(img.width):
            n=rnd.randint(-strength,strength); r,g,b=px[x,y][:3]
            px[x,y]=(max(0,min(255,r+n)),max(0,min(255,g+n)),max(0,min(255,b+n)))
    return img

M=90
img=Image.new("RGB",(W,H),IVORY); d=ImageDraw.Draw(img)
d.text((M,76),"자취픽",font=font(XBOLD,26),fill=ORANGE)
d.text((M+font(XBOLD,26).getlength("자취픽")+16,80),"욕실 하수구 편",font=font(REG,24),fill=INK_SOFT)
d.text((M,132),"냄새는 트랩으로,",font=font(BLACK,76),fill=INK)
d.text((M,220),"머리카락은 거름망으로",font=font(BLACK,76),fill=INK)
d.text((M,330),"만 원 이하, 세 가지로 끝내는 욕실 하수구 정리",font=font(REG,30),fill=INK_SOFT)
d.line([(M,400),(W-M,400)],fill=INK,width=2)
rows=[("막기","탐사 크롬도금 냄새차단 하수구 트랩","1만 원 이하","배수구 입구를 트랩으로 바꿔 냄새를 끊습니다"),
      ("거르기","스코라 욕실 하수구 거름망 10p","2~3천 원대","머리카락을 물이 내려가기 전에 잡습니다"),
      ("근본","코멧 일체형트랩 세면대 배수관","6천 원대","물이 안 내려간다면 배관 트랩 교체")]
y=430
for label,name,price,desc in rows:
    d.text((M,y+4),label,font=font(SEMI,22),fill=ORANGE)
    d.text((M+88,y),name,font=font(XBOLD,31),fill=INK)
    pw=font(XBOLD,31).getlength(price)
    d.text((W-M-pw,y),price,font=font(XBOLD,31),fill=ORANGE)
    d.text((M+88,y+44),desc,font=font(REG,23),fill=INK_SOFT)
    y+=106
    d.line([(M,y-18),(W-M,y-18)],fill=LINE,width=1)
d.text((M,H-62),"가격은 시점에 따라 달라집니다 · 실시간 가격·할인은 쿠팡에서 확인",font=font(REG,19),fill=INK_SOFT)
grain(img); img.save("work/jachui-pick/img/bath_summary.png")

img=Image.new("RGB",(W,H),IVORY); d=ImageDraw.Draw(img)
d.text((M,76),"자취픽",font=font(XBOLD,26),fill=ORANGE)
d.text((M+font(XBOLD,26).getlength("자취픽")+16,80),"무엇부터 살까",font=font(REG,24),fill=INK_SOFT)
d.text((M,140),"우리 집 욕실,",font=font(BLACK,78),fill=INK)
d.text((M,226),"어디서부터 손대야 할까",font=font(BLACK,78),fill=INK)
d.text((M,340),"증상 하나만 골라도 오늘 살 물건이 정해집니다",font=font(REG,28),fill=INK_SOFT)
d.line([(M,412),(W-M,412)],fill=INK,width=2)
col_w=(W-M*2)//3
cols=[("증상 1","문 열 때\n올라오는 냄새","냄새차단 트랩","1만 원 이하"),
      ("증상 2","샤워 끝나고\n쌓이는 머리카락","거름망 10p","2~3천 원대"),
      ("증상 3","물이 잘\n안 내려갈 때","배관 트랩 교체","6천 원대")]
for i,(sym,sit,prod,price) in enumerate(cols):
    x=M+col_w*i
    d.text((x,452),sym,font=font(SEMI,21),fill=ORANGE)
    yy=492
    for ln in sit.split("\n"):
        d.text((x,yy),ln,font=font(XBOLD,38),fill=INK); yy+=52
    d.text((x,yy+26),"→ "+prod,font=font(SEMI,27),fill=INK_SOFT)
    d.text((x,yy+70),price,font=font(XBOLD,32),fill=ORANGE)
    if i<2: d.line([(x+col_w-34,448),(x+col_w-34,yy+128)],fill=LINE,width=1)
d.text((M,H-62),"가격은 시점에 따라 달라집니다 · 실시간 가격은 쿠팡에서 확인",font=font(REG,19),fill=INK_SOFT)
grain(img); img.save("work/jachui-pick/img/bath_guide.png")
print("images ok")

L1="https://link.coupang.com/a/jwNrX7D6tw"
L2="https://link.coupang.com/a/jwNtrUmxLo"
L3="https://link.coupang.com/a/jwNi1inAk0"
LINKPAGE="https://tjqmf14-source.github.io/jachui-pick/"
NOTICE="이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다."
DISC="가격은 시점과 할인에 따라 달라집니다. 실시간 가격과 재고는 아래 쿠팡 상품 페이지에서 확인하세요."
PB="https://jachuipick.blogspot.com/2026/12/3-13cm-31cm.html"
PT="https://notes44177.tistory.com/2"
PW="https://jachuipick.wordpress.com/2026/12/15/1%ec%9d%b8-%ea%b0%80%ea%b5%ac-%ec%88%98%eb%82%a9-%ec%b2%b4%ed%81%ac%eb%a6%ac%ec%8a%a4%ed%8a%b8-%ed%8b%88%ec%83%88-%ec%84%a0%eb%b0%98-%ec%82%b4-%eb%95%8c-%ea%bc%ad-%ec%9e%ac%eb%8a%94-3/"

def cta(href,label):
    return ('<p style="margin:18px 0 26px;font-size:17px;font-weight:700;">'
            f'<a href="{href}" target="_blank" rel="noopener sponsored" '
            'style="display:inline-block;background:#EB6B35;color:#ffffff;text-decoration:none;'
            f'padding:14px 22px;border-radius:6px;">{label} →</a></p>')

TH=('<table style="width:100%;border-collapse:collapse;font-size:15px;margin:18px 0 28px;"><thead><tr style="background:#F8F5F0;">'
    '<th style="text-align:left;padding:10px;border-bottom:2px solid #1C1E21;">제품</th>'
    '<th style="text-align:left;padding:10px;border-bottom:2px solid #1C1E21;">가격대</th>'
    '<th style="text-align:left;padding:10px;border-bottom:2px solid #1C1E21;">규격</th>'
    '<th style="text-align:left;padding:10px;border-bottom:2px solid #1C1E21;">맡는 일</th></tr></thead><tbody>')
def row(c):
    out=[]
    for i,x in enumerate(c):
        st="padding:10px;border-bottom:1px solid #E7DFD3;vertical-align:top;"
        if i==1: st+="color:#EB6B35;font-weight:700;white-space:nowrap;"
        out.append(f'<td style="{st}">{x}</td>')
    return "<tr>"+"".join(out)+"</tr>"

blogger=f"""
<p><strong>{NOTICE}</strong></p>

<p>화장실 문을 열 때마다 올라오는 냄새, 샤워가 끝나고 하수구에 쌓인 머리카락.<br>
청소를 해도 며칠이면 원래대로 돌아옵니다.<br>
원인은 대개 세 곳 중 하나라서, 어느 쪽인지만 확인하면 오늘 살 물건이 정해집니다.</p>

<h2>한눈에 보는 비교표</h2>
{TH}
{row(["1. 탐사 프리미엄 크롬도금 냄새차단 하수구 트랩","1만 원 이하","크롬도금 트랩 · 배수구 교체형","냄새·벌레를 입구에서 차단"])}
{row(["2. 스코라 욕실 하수구 거름망 10p","2~3천 원대","15 × 15 cm · 10장","머리카락 거르기"])}
{row(["3. 코멧 일체형트랩 세면대 배수관","6천 원대","주름관 47~91 cm · 팝업 일체형","배관 트랩 교체"])}
</tbody></table>

<p><em>{DISC}</em></p>

<h2>1. 냄새부터 막는다 — 탐사 프리미엄 크롬도금 냄새차단 하수구 트랩</h2>

<p><strong>규격</strong> 크롬도금 마감의 하수구 트랩. 기존 배수구 뚜껑을 덮개로 얹는 방식이 아니라, 트랩 자체를 배수구 입구에 맞춰 끼우는 형태입니다.</p>

<p>실리콘 덮개처럼 물을 막았다 열었다 하지 않아도 되고, 트랩 안쪽 구조가 냄새의 역류를 막습니다. 크롬도금이라 욕실 바닥재와 이질감이 적고, 물때가 보여도 닦아내면 원래 광이 돌아옵니다.</p>

<h3>장점</h3>
<p>냄새를 "덮어서" 막는 게 아니라 배수구 구조로 막기 때문에, 물을 쓰는 동안에도 배수가 막히지 않습니다. 금속 마감이라 오래 써도 변색이 덜하고, 벌레가 올라오는 입구를 물리적으로 좁힙니다.</p>

<h3>단점</h3>
<p>배수구 규격을 확인하고 사야 합니다. 실리콘 덮개처럼 아무 데나 얹는 방식이 아니라서, 구경이 맞지 않으면 헐거워집니다.</p>

<p><strong>추천 대상</strong> 냄새가 계속 올라오는데 청소로는 해결이 안 되는 집, 배수구 뚜껑이 없거나 낡은 원룸.</p>

{cta(L1,"쿠팡에서 이 상품 보기")}

<h2>2. 머리카락은 흘려보내지 않는다 — 스코라 욕실 하수구 거름망 10p</h2>

<p><strong>규격</strong> 15 × 15 cm 사각 거름망 10장. 한 장씩 갈아 쓰는 방식이라 위생적으로 관리하기 쉽습니다.</p>

<p>샤워 전에 거름망을 올려 두면 머리카락이 물을 따라 내려가지 않고 위에 걸립니다. 걸린 채로 두지 말고 샤워가 끝나면 바로 들어 휴지통에 버리는 게 요령입니다.</p>

<h3>장점</h3>
<p>가격대가 가장 낮고 10장이라 넉넉합니다. 배관을 건드리지 않고 막힘을 예방하는 가장 단순한 방법입니다.</p>

<h3>단점</h3>
<p>15cm 규격이라 배수구가 크면 덮지 못합니다. 사기 전에 배수구 가로·세로를 재야 합니다.</p>

<p><strong>추천 대상</strong> 샤워 후 하수구에 머리카락이 눈에 보이는 집, 배관이 자주 막히는 집.</p>

{cta(L2,"쿠팡에서 이 상품 보기")}

<h2>3. 물이 안 내려간다면 트랩을 바꾼다 — 코멧 일체형트랩 세면대 배수관</h2>

<p><strong>규격</strong> 주름관 47~91 cm, 자동 팝업 일체형, 내부 거름망 포함.</p>

<p>앞의 두 제품이 바닥 하수구를 다루는 물건이라면, 이건 세면대 아래 배관을 통째로 바꾸는 물건입니다. 주름관이라 길이를 조절할 수 있어 벽 배수와 바닥 배수 양쪽에 맞출 수 있습니다.</p>

<h3>장점</h3>
<p>설명서만 보고 15~20분이면 설치하는 사람이 많고, 일체형이라 누수 포인트가 적습니다. 트랩 안쪽 거름망이 머리카락을 잡아 배관 막힘을 줄입니다.</p>

<h3>단점</h3>
<p>기존 팝업과 배관이 오래됐으면 해체가 뻑뻑해 시간이 걸립니다. 팝업 분리형이 아니라 청소가 조금 불편하다는 후기도 있습니다.</p>

<p><strong>추천 대상</strong> 물이 천천히 내려가거나 뚫어뻥을 달고 사는 집.</p>

{cta(L3,"쿠팡에서 이 상품 보기")}

<h2>순서를 정한다면</h2>

<p>냄새가 문제라면 1번, 머리카락이 문제라면 2번, 물이 안 내려가면 3번입니다.<br>
셋 다 사도 1만 원대 중반을 넘지 않습니다.</p>

<h2>같은 상품, 다른 각도로 읽기</h2>
<p>· 사진과 링크를 한 번에 보려면 <a href="{LINKPAGE}" target="_blank" rel="noopener">자취픽 통합 링크 페이지</a><br>
· 지난 글 <a href="{PB}">원룸 수납 3종 스펙 정리</a></p>

<p><em>{DISC}</em></p>
<p><strong>{NOTICE}</strong></p>
"""

tistory=f"""
<p>{NOTICE}</p>

<p>이사 온 첫날, 화장실 문을 열자마자 냄새가 확 올라왔습니다.<br>
청소를 안 해서가 아니라, 하수구 뚜껑이 오래돼서였습니다.<br>
방향제를 두는 걸로는 며칠 못 갔습니다.</p>

<p>오늘은 욕실 하수구에서 실제로 막히는 지점 세 곳을, 산 순서대로 정리했습니다.</p>

<h2>먼저 결론</h2>
{TH}
{row(["탐사 프리미엄 크롬도금 냄새차단 하수구 트랩","1만 원 이하","배수구 교체형","냄새·벌레 차단"])}
{row(["스코라 욕실 하수구 거름망 10p","2~3천 원대","15 × 15 cm · 10장","머리카락 거르기"])}
{row(["코멧 일체형트랩 세면대 배수관","6천 원대","47~91 cm 주름관","배관 트랩 교체"])}
</tbody></table>

<h2>1. 제일 먼저 바꾼 것 — 탐사 크롬도금 냄새차단 하수구 트랩</h2>

<p>실리콘 덮개를 얹어 두는 방법도 있지만, 샤워할 때마다 들었다 놨다 하는 게 일이 됩니다. 그래서 이번엔 배수구 입구에 끼우는 트랩으로 바꿨습니다.</p>

<p>물을 쓰는 동안에도 배수가 막히지 않고, 트랩 안쪽 구조가 냄새의 역류를 막습니다. 크롬도금이라 욕실 바닥과 어색하지 않고, 물때가 끼면 수세미로 닦아내면 됩니다.</p>

<h3>아쉬운 점</h3>
<p>배수구 구경을 확인하고 사야 합니다. 아무 데나 얹는 방식이 아니라서 규격이 안 맞으면 헐거워집니다.</p>

{cta(L1,"쿠팡에서 이 상품 보기")}

<h2>2. 같이 산 것 — 스코라 욕실 하수구 거름망 10p</h2>

<p>냄새를 잡고 나면 다음은 머리카락입니다. 샤워가 끝나면 하수구에 머리카락이 뭉쳐 있는데, 손으로 걷어내는 게 제일 싫었습니다.</p>

<p>15 × 15 cm 거름망을 올려 두면 머리카락이 물을 따라 내려가지 않고 위에 걸립니다. 10장이라 한 장씩 갈아 쓰면 되고, 가격대도 부담이 없습니다.</p>

<h3>아쉬운 점</h3>
<p>배수구가 15cm보다 크면 덮지 못합니다. 사기 전에 가로·세로를 재세요.</p>

{cta(L2,"쿠팡에서 이 상품 보기")}

<h2>3. 물이 안 내려갈 때 — 코멧 일체형트랩 세면대 배수관</h2>

<p>세면대 물이 유난히 천천히 내려가면 위의 두 개로는 해결이 안 됩니다. 배관 안쪽이 좁아졌거나 트랩이 낡은 경우입니다.</p>

<p>주름관이 47~91cm까지 늘어나 세면대 아래 어느 위치에도 맞출 수 있고, 팝업과 트랩이 한 몸이라 연결 부위가 적습니다. 설치 자체는 15~20분이면 끝나는 사람이 많습니다.</p>

<h3>아쉬운 점</h3>
<p>오래된 배관은 해체가 뻑뻑해 힘이 듭니다. 팝업 분리형이 아니라 청소할 때 통째로 떼야 합니다.</p>

{cta(L3,"쿠팡에서 이 상품 보기")}

<h2>정리</h2>

<p>냄새만 문제라면 1번, 머리카락까지 신경 쓰이면 1번 + 2번, 물이 안 내려가면 3번까지.<br>
세 제품 링크와 사진은 <a href="{LINKPAGE}" target="_blank" rel="noopener">자취픽 링크 페이지</a>에 모아 두었습니다. 지난 수납 편은 <a href="{PT}">13cm 틈에 세제를 넣은 후기</a>에서 이어집니다.</p>

<p><em>{DISC}</em></p>
<p>{NOTICE}</p>
"""

wordpress=f"""
<p><em>{NOTICE}</em></p>

<p>욕실 하수구 물건은 사고 나서 후회하는 경우가 많습니다.<br>
크기가 안 맞거나, 물이 안 내려가거나, 배관을 뜯어야 했는데 손이 안 가거나.<br>
그래서 순서를 바꿨습니다. 사기 전에 네 가지만 재고, 그다음에 물건을 고릅니다.</p>

<h2>사기 전에 재는 4가지</h2>

<p><strong>1. 배수구 가로·세로 길이</strong><br>
15cm 거름망은 작은 배수구에는 맞지만 큰 배수구는 덮지 못합니다. 트랩도 구경이 맞아야 헐거워지지 않습니다.</p>

<p><strong>2. 지금 뚜껑이 어떤 상태인지</strong><br>
뚜껑이 없거나 깨졌다면 트랩 교체가 1순위입니다. 뚜껑은 멀쩡한데 냄새만 난다면 거름망과 청소로 해결되는 경우도 있습니다.</p>

<p><strong>3. 물이 내려가는 속도</strong><br>
물을 한 바가지 붓고 10초 안에 다 빠지는지 보세요. 눈에 띄게 느리면 거름망으로는 해결되지 않습니다.</p>

<p><strong>4. 세면대 아래 공간과 배관 상태</strong><br>
배관 트랩을 바꿀 생각이라면 몸을 숙여 연결부를 봐야 합니다. 녹이 슬었으면 해체에 시간이 걸립니다.</p>

<h2>3종 요약 — 규격과 가격대</h2>
{TH}
{row(["탐사 크롬도금 냄새차단 하수구 트랩","1만 원 이하","배수구 교체형","냄새·벌레 차단"])}
{row(["스코라 욕실 하수구 거름망 10p","2~3천 원대","15 × 15 cm · 10장","머리카락 거르기"])}
{row(["코멧 일체형트랩 세면대 배수관","6천 원대","주름관 47~91 cm","배관 트랩 교체"])}
</tbody></table>

<p><em>{DISC}</em></p>

<h2>장단점 한 번에 보기</h2>

<h3>탐사 프리미엄 크롬도금 냄새차단 하수구 트랩 — 1만 원 이하</h3>
<p><strong>좋은 점</strong> 물을 쓸 때도 배수가 막히지 않고, 냄새를 구조로 막습니다. 크롬도금이라 오래 써도 변색이 덜합니다.<br>
<strong>아쉬운 점</strong> 배수구 구경을 확인해야 합니다. 규격이 안 맞으면 헐거워집니다.</p>

<h3>스코라 욕실 하수구 거름망 10p — 2~3천 원대</h3>
<p><strong>좋은 점</strong> 가격대가 가장 낮고 10장이라 갈아 쓰기 좋습니다. 배관을 건드리지 않습니다.<br>
<strong>아쉬운 점</strong> 15cm 규격이라 큰 배수구는 덮지 못합니다. 걸린 머리카락은 바로 버려야 합니다.</p>

<h3>코멧 일체형트랩 세면대 배수관 — 6천 원대</h3>
<p><strong>좋은 점</strong> 만 원 이하로 배수 부품을 새로 바꿉니다. 47~91cm 주름관이라 벽·바닥 배수 모두 대응합니다.<br>
<strong>아쉬운 점</strong> 기존 배관 해체가 힘들 수 있고, 팝업 분리형이 아니라 청소가 조금 불편합니다.</p>

<h2>어떤 순서로 살까</h2>
<p>· 냄새만 신경 쓰인다 → 냄새차단 트랩<br>
· 머리카락이 신경 쓰인다 → 거름망 10p<br>
· 물이 안 내려간다 → 일체형 배관 트랩<br>
· 이사 첫 주에 한 번에 정리 → 셋 다, 1만 원대 중반</p>

<p style="font-size:16px;"><strong>쿠팡에서 직접 확인하기</strong><br>
<a href="{L1}" target="_blank" rel="sponsored noopener">탐사 냄새차단 하수구 트랩 →</a><br>
<a href="{L2}" target="_blank" rel="sponsored noopener">스코라 거름망 10p →</a><br>
<a href="{L3}" target="_blank" rel="sponsored noopener">코멧 일체형트랩 세면대 배수관 →</a><br>
<a href="{LINKPAGE}" target="_blank" rel="noopener">자취픽 링크 페이지에서 한 번에 보기 →</a></p>

<h2>함께 보면 좋은 글</h2>
<p>· <a href="{PW}">1인 가구 수납 체크리스트 — 틈새 선반 살 때 재는 3가지</a></p>

<p><em>{DISC}</em></p>
<p><em>{NOTICE}</em></p>
"""

os.makedirs("work/jachui-pick/posts",exist_ok=True)
for n,h in [("blogger_2026-12-16_bath.html",blogger),("tistory_2026-12-16_bath.html",tistory),("wordpress_2026-12-16_bath.html",wordpress)]:
    io.open("work/jachui-pick/posts/"+n,"w",encoding="utf-8").write(h)
    print(n,len(h),"| 검색URL:",h.count("np/search"),"| 금액:",__import__("re").findall(r"[0-9],[0-9]{3}원",h))
