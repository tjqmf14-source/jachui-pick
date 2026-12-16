# -*- coding: utf-8 -*-
"""2026-12-16 욕실 배수구 편 — 링크 페이지 갱신"""
import io, urllib.parse, re

p = "work/jachui-pick/index.html"
s = io.open(p, encoding="utf-8").read()

def q(name):
    return "https://www.coupang.com/np/search?q=" + urllib.parse.quote(name)

P1, P2, P3 = ("코멧 홈 냄새차단 실리콘 배수구 커버 20 x 20 cm",
              "코멧 홈 트랩 거름망 스크래퍼",
              "코멧 일체형트랩 세면대 배관 팝업일체형")

ARROW = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" '
         'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
         '<path d="M9 5l7 7-7 7"/></svg>')


def card(href, rank, tag, name, price=None, note=None, go="보러 가기", sponsored=True):
    rel = 'noopener noreferrer sponsored' if sponsored else 'noopener'
    if price:
        bottom = f'<div class="price"><small>쿠팡</small>{price}</div>'
    else:
        bottom = f'<div class="note">{note}</div>'
    return f'''    <a class="card" href="{href}" target="_blank" rel="{rel}">
      <div class="card-top">
        <span class="rank">{rank}</span>
        <span class="tag">{tag}</span>
      </div>
      <h3>{name}</h3>
      <div class="card-bottom">
        {bottom}
        <span class="go">{go}
          {ARROW}
        </span>
      </div>
    </a>
'''

# 1) 메타 정보
s = s.replace(
    '<meta name="description" content="자취·오피스텔 살림에 진짜 도움이 되는 물건을 골라 소개합니다. 이번 주 원룸 수납 3종 — 13cm 틈새 선반·31cm 슬림서랍장·철제 트롤리.">',
    '<meta name="description" content="자취·오피스텔 살림에 진짜 도움이 되는 물건을 골라 소개합니다. 오늘의 욕실 배수구 3종 — 실리콘 커버 3,800원·트랩 거름망 3,420원·일체형트랩 6,267원.">')
s = s.replace('<meta property="og:title" content="자취픽 · 원룸 수납 큐레이션">',
              '<meta property="og:title" content="자취픽 · 욕실 배수구 큐레이션">')
s = s.replace('<meta property="og:description" content="자취·오피스텔 살림에 진짜 도움이 되는 물건을 골라 소개합니다. 이번 주 원룸 수납 3종.">',
              '<meta property="og:description" content="자취·오피스텔 살림에 진짜 도움이 되는 물건을 골라 소개합니다. 오늘의 욕실 배수구 3종.">')

# 2) 배지/이름 (삭제된 인스타 핸들 제거)
s = s.replace('<span class="name">@jachui.pick</span>', '<span class="name">자취픽</span>')
s = s.replace('© 2026 @jachui.pick · 표시 가격은', '© 2026 자취픽 · 표시 가격은')

# 3) 오늘의 추천 섹션 (기존 원룸 수납 섹션을 욕실로 교체)
old_head = '''  <div class="section-head">
    <h2>이번 주 추천 · 원룸 수납 3종</h2>
    <span>1만 원대</span>
  </div>'''
new_head = '''  <div class="section-head">
    <h2>오늘의 추천 · 욕실 배수구 3종</h2>
    <span>7천 원 이하</span>
  </div>'''
assert old_head in s
s = s.replace(old_head, new_head)

# 첫 카드 블록(수납 3종)을 욕실 3종으로 교체
start = s.index(new_head) + len(new_head)
cards_start = s.index('<div class="cards">', start)
first_cards_end = s.index('  </div>\n\n  <div class="section-head" style="margin-top:26px">', cards_start)
bath_cards = '''<div class="cards">

''' + card(q(P1), "1", "냄새·벌레 차단", "코멧 홈 냄새차단 실리콘 배수구 커버 20 × 20 cm, 2개", "3,800원") \
     + "\n" + card(q(P2), "2", "머리카락 거르기", "코멧 홈 트랩 거름망 + 스크래퍼", "3,420원") \
     + "\n" + card(q(P3), "3", "배수 통로 교체", "코멧 일체형트랩 세면대 배수관 팝업일체형", "6,267원") \
     + "\n  "
s = s[:cards_start] + bath_cards + s[first_cards_end + len('  </div>'):]

# 4) 블로그 리뷰 섹션 → 오늘 글 3건
blog_start = s.index('<div class="section-head" style="margin-top:26px">\n    <h2>블로그 리뷰</h2>')
blog_cards_start = s.index('<div class="cards">', blog_start)
blog_cards_end = s.index('  </div>\n\n  <div class="section-head" style="margin-top:26px">', blog_cards_start)
blog_cards = '''<div class="cards">

''' + card("https://jachuipick.blogspot.com/2026/12/2020-4791cm.html", "B", "스펙 비교",
          "욕실 배수구 커버·거름망·트랩 스펙 비교 — 뭘 먼저 사야 하나",
          note="구글 블로그 · 자취픽 살림노트", go="읽기", sponsored=False) \
     + "\n" + card("https://notes44177.tistory.com/3", "T", "실사용 후기",
                   "자취방 화장실 냄새, 3,800원 실리콘 커버로 잡았어요",
                   note="티스토리 · 가성비 리뷰형", go="읽기", sponsored=False) \
     + "\n" + card("https://jachuipick.wordpress.com/2026/12/16/1%ec%9d%b8-%ea%b0%80%ea%b5%ac-%ec%9a%95%ec%8b%a4-%eb%b0%b0%ec%88%98%ea%b5%ac-%ec%b2%b4%ed%81%ac%eb%a6%ac%ec%8a%a4%ed%8a%b8-%ec%82%ac%ea%b8%b0-%ec%a0%84%ec%97%90-%ec%9e%ac%eb%8a%94-4%ea%b0%80/",
                   "W", "체크리스트", "1인 가구 욕실 배수구 체크리스트 — 재는 4가지와 장단점",
                   note="워드프레스 · 장단점 요약", go="읽기", sponsored=False) \
     + "\n  "
s = s[:blog_cards_start] + blog_cards + s[blog_cards_end + len('  </div>'):]

# 5) 수납 3종 섹션 제목을 '지난 추천'으로
s = s.replace('<h2>지난 추천 · 자취 생필품 3종</h2>', '<h2>지난 추천 · 원룸 수납 3종</h2>', 1)
s = s.replace('<h2>지난주 주방 선반 3종</h2>', '<h2>지난 추천 · 자취 생필품·주방 선반</h2>', 1)

# 6) 인스타 팔로우 버튼 → 구글 블로그 버튼
old_follow = s[s.index('  <a class="follow"'):s.index('</a>', s.index('  <a class="follow"')) + 4]
new_follow = '''  <a class="follow" href="https://jachuipick.blogspot.com/" target="_blank" rel="noopener">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      <path d="M4 5.5A1.5 1.5 0 0 1 5.5 4h13A1.5 1.5 0 0 1 20 5.5v13a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 18.5z"/>
      <path d="M8 9h8M8 13h8M8 17h5"/>
    </svg>
    구글 블로그에서 더 보기
  </a>'''
s = s.replace(old_follow, new_follow)

io.open(p, "w", encoding="utf-8").write(s)
print("updated", len(s))
print("인스타 링크 남음:", s.count("instagram.com"))
