# jachui-pick — 자취픽 링크 페이지

인스타그램 **[@jachui.pick](https://www.instagram.com/jachui.pick/)** 프로필의 "웹사이트" 칸에 연결하는
모바일 링크 페이지입니다.

- 라이브: <https://tjqmf14-source.github.io/jachui-pick/>
- 파일: `index.html` 단일 파일 (외부 의존성은 Pretendard 웹폰트 CDN 하나뿐)

## 상품 바꾸는 방법

`index.html`에서 카드 하나(`<a class="card" ...>`)를 통째로 복사해 아래 값만 바꾸면 됩니다.

| 바꿀 값 | 위치 |
| --- | --- |
| 상품 링크 | `<a class="card" href="...">` |
| 순번 | `<span class="rank">1</span>` |
| 짧은 태그 | `<span class="tag">냉장고 옆 틈새</span>` |
| 상품명 | `<h3>...</h3>` |
| 가격 | `<div class="price"><small>쿠팡</small>13,690원</div>` |

쇼핑몰 링크를 쿠팡 파트너스 단축 링크(`https://link.coupang.com/a/...`)로 바꿀 때도 `href`만 교체하면 됩니다.
`rel="noopener noreferrer sponsored"`는 그대로 두세요(파트너스 고지 목적).

## 브랜드 톤

- 배경 웜 아이보리 `#F8F5F0`
- 포인트 코지 웜 오렌지 `#EB6B35`
- 텍스트 소프트 블랙 `#1C1E21`
- 폰트 Pretendard (Variable, jsDelivr CDN)

## 고지 문구 (필수)

> 이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.

쿠팡 파트너스 활동 ID: `AF4542277`

## 배포

`main` 브랜치 루트(`/`)를 GitHub Pages 소스로 사용합니다.
수정 후 `git push` 하면 1~2분 안에 라이브에 반영됩니다.
