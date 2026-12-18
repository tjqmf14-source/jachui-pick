# -*- coding: utf-8 -*-
"""2026-12-18 링크 페이지(index.html) 갱신
- 오늘의 추천: 책상·멀티탭 케이블 정리 3종 (직링크, 가격대 표기)
- 블로그 리뷰 3건: 인자로 받은 오늘 발행 URL
- 지난 추천: 욕실 하수구 3종(단축 링크) · 원룸 수납 3종(단축 링크, 12/16 이후 누락돼 있던 것 복원) · 자취 생필품 3종 · 주방 선반 3종
사용: python3 update_linkpage_1218.py <blogger_url> <tistory_url> <wordpress_url>
"""
import io
import re
import sys

BLOGGER_URL, TISTORY_URL, WORDPRESS_URL = sys.argv[1], sys.argv[2], sys.argv[3]

ARROW = ('\n          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" '
         'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>\n        ')

PRODUCT = [
    ("1", "멀티탭 숨기기", "코멧 멀티탭 케이블 정리함, 화이트 (대형)", "6~7천 원대",
     "https://www.coupang.com/vp/products/5417829821"),
    ("2", "남는 선 묶기", "엔더 벨크로 케이블 타이, 50개", "3~5천 원대",
     "https://www.coupang.com/vp/products/8034588083"),
    ("3", "흐르는 선 고정", "아이앤트 케이블 선정리 클립 홀더, 30개 (투명)", "8~9천 원대",
     "https://www.coupang.com/vp/products/6142720061"),
]

BATH = [
    ("1", "냄새·벌레 차단", "탐사 프리미엄 크롬도금 냄새차단 하수구 트랩", "1만 원 이하",
     "https://link.coupang.com/a/jwNrX7D6tw"),
    ("2", "머리카락 거르기", "스코라 욕실 하수구 거름망 10p (15×15cm)", "2~3천 원대",
     "https://link.coupang.com/a/jwNtrUmxLo"),
    ("3", "배수 통로 교체", "코멧 일체형트랩 세면대 배수관 팝업일체형 (47~91cm)", "6천 원대",
     "https://link.coupang.com/a/jwNi1inAk0"),
]

STORAGE = [
    ("1", "세탁기 옆 13cm", "코멧 이동식 틈새 선반, 화이트, 3단", "1만 원대",
     "https://link.coupang.com/a/jwhZGcJyAm"),
    ("2", "책상 아래 31cm", "코멧 국내생산 모던 슬림서랍장, 화이트, 310mm, 3단", "1만 원대",
     "https://link.coupang.com/a/jwh4ceU6PA"),
    ("3", "주방 한 칸", "이동식 트롤리 철제 3단 수납 선반 (원목 상판)", "1만 원대",
     "https://link.coupang.com/a/jwh6bGOxTE"),
]

LIFE = [
    ("1", "설거지", "탐사 베이킹소다 주방세제 레몬향 780ml", "베이킹소다로 기름기까지",
     "https://link.coupang.com/a/jtNLl6rPdQ"),
    ("2", "화장지", "코멧 순백 3겹 라벤더 바닐라 롤 화장지 30m 30롤", "한 번 사두면 몇 달은",
     "https://link.coupang.com/a/jtNMvrGNyK"),
    ("3", "물티슈", "코멧 오리지널 유아용 아기물티슈 캡형 100매 × 10개", "캡형 · 100매 10개",
     "https://www.coupang.com/vp/products/188227098?itemId=537550763&vendorItemId=4403776090"),
]

KITCHEN = [
    ("1", "냉장고 옆 틈새", "비바베이직 냉장고 사이드 틈새 자석 선반 (화이트)", "가격은 쿠팡에서 확인",
     "https://www.coupang.com/vp/products/8634357777"),
    ("2", "선반 밑 빈 공간", "월드판다 철제 길이조절 걸이형 언더선반 (화이트, 2개)", "가격은 쿠팡에서 확인",
     "https://www.coupang.com/vp/products/8976522078"),
    ("3", "싱크대 위 2단", "라이프브라운 길이조절 슬라이드 주방선반 2단", "가격은 쿠팡에서 확인",
     "https://www.coupang.com/vp/products/8666213128"),
]

REVIEWS = [
    ("B", "스펙 비교", "책상 케이블 정리 멀티탭 정리함·벨크로 타이·클립 비교",
     "구글 블로그 · 자취픽 살림노트", BLOGGER_URL),
    ("T", "실사용 후기", "원룸 책상 전선정리 멀티탭 정리함·케이블 타이 실사용 후기",
     "티스토리 · 가성비 리뷰형", TISTORY_URL),
    ("W", "체크리스트", "책상 전선정리 추천 살 때 체크하는 4가지와 3종 장단점",
     "워드프레스 · 장단점 요약", WORDPRESS_URL),
]


def product_cards(items):
    out = []
    for rank, tag, name, price, href in items:
        out.append(f'''    <a class="card" href="{href}" target="_blank" rel="noopener noreferrer sponsored">
      <div class="card-top">
        <span class="rank">{rank}</span>
        <span class="tag">{tag}</span>
      </div>
      <h3>{name}</h3>
      <div class="card-bottom">
        <div class="price"><small>쿠팡</small>{price}</div>
        <span class="go">보러 가기{ARROW}</span>
      </div>
    </a>
''')
    return "\n".join(out)


def note_cards(items):
    """지난 추천 카드 중 가격 대신 짧은 메모를 쓰는 항목"""
    out = []
    for rank, tag, name, note, href in items:
        out.append(f'''    <a class="card" href="{href}" target="_blank" rel="noopener noreferrer sponsored">
      <div class="card-top">
        <span class="rank">{rank}</span>
        <span class="tag">{tag}</span>
      </div>
      <h3>{name}</h3>
      <div class="card-bottom">
        <div class="note">{note}</div>
        <span class="go">보러 가기{ARROW}</span>
      </div>
    </a>
''')
    return "\n".join(out)


def review_cards(items):
    out = []
    for rank, tag, name, note, href in items:
        out.append(f'''    <a class="card" href="{href}" target="_blank" rel="noopener">
      <div class="card-top">
        <span class="rank">{rank}</span>
        <span class="tag">{tag}</span>
      </div>
      <h3>{name}</h3>
      <div class="card-bottom">
        <div class="note">{note}</div>
        <span class="go">읽기{ARROW}</span>
      </div>
    </a>
''')
    return "\n".join(out)


def section(title, subtitle, cards_html, margin=False):
    style = ' style="margin-top:26px"' if margin else ""
    return f'''  <div class="section-head"{style}>
    <h2>{title}</h2>
    <span>{subtitle}</span>
  </div>

  <div class="cards">

{cards_html}
  </div>

'''


body = (
    section("오늘의 추천 · 책상·멀티탭 케이블 정리 3종", "가격대 표시", product_cards(PRODUCT))
    + section("블로그 리뷰", "같은 상품, 다른 각도", review_cards(REVIEWS), margin=True)
    + section("지난 추천 · 욕실 하수구 3종", "가격은 쿠팡에서 확인", product_cards(BATH), margin=True)
    + section("지난 추천 · 원룸 수납 3종", "가격은 쿠팡에서 확인", product_cards(STORAGE), margin=True)
    + section("지난 추천 · 자취 생필품 3종", "가격은 쿠팡에서 확인", note_cards(LIFE), margin=True)
    + section("지난 추천 · 주방 선반 3종", "가격은 쿠팡 기준", note_cards(KITCHEN), margin=True)
)

path = "work/jachui-pick/index.html"
html = io.open(path, encoding="utf-8").read()

start = html.index('  <div class="section-head">')
end = html.index('  <a class="follow"')
html = html[:start] + body + html[end:]

# meta / og 갱신
html = html.replace(
    '<meta name="description" content="자취·오피스텔 살림에 진짜 도움이 되는 물건을 골라 소개합니다. 오늘의 욕실 하수구 3종 — 냄새차단 트랩·거름망 10p·일체형 배관 트랩. 실시간 가격은 쿠팡에서 확인하세요.">',
    '<meta name="description" content="자취·오피스텔 살림에 진짜 도움이 되는 물건을 골라 소개합니다. 오늘의 책상·멀티탭 케이블 정리 3종 — 멀티탭 케이블 정리함·벨크로 케이블 타이·선정리 클립. 실시간 가격은 쿠팡에서 확인하세요.">')
html = html.replace('<meta property="og:title" content="자취픽 · 욕실 배수구 큐레이션">',
                    '<meta property="og:title" content="자취픽 · 책상·멀티탭 케이블 정리 큐레이션">')
html = html.replace('<meta property="og:description" content="자취·오피스텔 살림에 진짜 도움이 되는 물건을 골라 소개합니다. 오늘의 욕실 배수구 3종.">',
                    '<meta property="og:description" content="자취·오피스텔 살림에 진짜 도움이 되는 물건을 골라 소개합니다. 오늘의 책상·멀티탭 케이블 정리 3종.">')

# 인스타 문구가 남은 주석 정리
html = html.replace("/* ── 인스타 버튼 ── */", "/* ── 블로그 버튼 ── */")
html = html.replace("<!-- GA4 클릭 추적: 상품 카드·블로그 카드·인스타 버튼 클릭을 product_click 이벤트로 전송 -->",
                    "<!-- GA4 클릭 추적: 상품 카드·블로그 카드·블로그 홈 버튼 클릭을 product_click 이벤트로 전송 -->")

io.open(path, "w", encoding="utf-8").write(html)

# 검증
checks = {
    "np/search": html.count("np/search"),
    "exact_won": re.findall(r"\d{1,3},\d{3}\s*원", html),
    "insta": html.count("인스타"),
    "유튜브": html.count("유튜브"),
    "coupang direct": html.count("coupang.com/vp/products"),
    "short links": html.count("link.coupang.com/a/"),
    "section-head": html.count('class="section-head"'),
}
print("updated", path, len(html))
print(checks)
