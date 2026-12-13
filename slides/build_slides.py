"""Turns output/grandma_version.md into a simple, big-font HTML slide deck.

Writes two files:
  slides/index.html     a complete standalone page (for opening directly / GitHub)
  slides/fragment.html  the same page without <!doctype>/<html>/<head>/<body>,
                         ready to hand to the Artifact tool, which supplies those.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "output" / "grandma_version.md"
OUT_DIR = Path(__file__).resolve().parent

HEAD_EXTRA = """\
<title>뇌 만들기 이야기</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&family=Noto+Sans+KR:wght@400;500;700&display=swap">
<style>
  /* 레이아웃: 가운데 카드 한 장 + 점 표시 + 큼직한 이전/다음 버튼, 전부 화면 중앙 정렬 */
  :root {
    --bg: #f6efe2;
    --card: #fffdf8;
    --ink: #3a2f22;
    --muted: #8a7a63;
    --accent: #c0632f;
    --accent-ink: #fffaf2;
    color-scheme: light;
  }
  @media (prefers-color-scheme: dark) {
    :root:not([data-theme="light"]) {
      --bg: #231d16; --card: #2f271d; --ink: #f2e8d8; --muted: #b7a88e;
      --accent: #e08a52; --accent-ink: #231d16; color-scheme: dark;
    }
  }
  :root[data-theme="dark"] {
    --bg: #231d16; --card: #2f271d; --ink: #f2e8d8; --muted: #b7a88e;
    --accent: #e08a52; --accent-ink: #231d16; color-scheme: dark;
  }
  * { box-sizing: border-box; }
  html, body { height: 100%; }
  body {
    background: var(--bg); color: var(--ink); margin: 0;
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    font-family: "Noto Sans KR", "Apple SD Gothic Neo", sans-serif;
    padding-left: max(16px, env(safe-area-inset-left, 0px));
    padding-right: max(16px, env(safe-area-inset-right, 0px));
    padding-block: 32px;
  }
  .deck { width: 100%; max-width: 560px; }
  .slide {
    display: none; background: var(--card); border-radius: 28px;
    padding: 48px 36px; text-align: center;
    box-shadow: 0 16px 40px rgba(58, 47, 34, 0.12);
    min-height: 320px; flex-direction: column; justify-content: center;
  }
  .slide.active { display: flex; animation: rise 0.35s ease-out; }
  @keyframes rise { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
  @media (prefers-reduced-motion: reduce) { .slide.active { animation: none; } }
  .slide h1 {
    font-family: "Gowun Batang", serif; font-weight: 700;
    font-size: clamp(24px, 6vw, 30px); line-height: 1.4; color: var(--accent);
    margin: 0 0 22px; text-wrap: balance;
  }
  .slide p { font-size: clamp(18px, 4.6vw, 21px); line-height: 1.85; margin: 0; }
  .dots { display: flex; justify-content: center; gap: 10px; margin-top: 28px; }
  .dots span { width: 10px; height: 10px; border-radius: 50%; background: var(--muted); opacity: 0.35; }
  .dots span.on { opacity: 1; background: var(--accent); }
  .nav { display: flex; justify-content: space-between; align-items: center; margin-top: 20px; gap: 16px; }
  button {
    font-family: inherit; font-size: 19px; font-weight: 500; padding: 14px 28px;
    border-radius: 16px; border: none; background: var(--accent); color: var(--accent-ink);
    cursor: pointer;
  }
  button:disabled { opacity: 0.35; cursor: default; }
  .counter { font-size: 15px; color: var(--muted); font-variant-numeric: tabular-nums; }
</style>
"""

BODY_TEMPLATE = """\
<div class="deck">
{slides}  <div class="dots">{dots}</div>
  <div class="nav">
    <button id="prev" aria-label="이전 장">← 이전</button>
    <span class="counter"><span id="cur">1</span> / {total}장</span>
    <button id="next" aria-label="다음 장">다음 →</button>
  </div>
</div>
<script>
  const slides = Array.from(document.querySelectorAll('.slide'));
  const dots = Array.from(document.querySelectorAll('.dots span'));
  let i = 0;
  function render() {{
    slides.forEach((s, idx) => s.classList.toggle('active', idx === i));
    dots.forEach((d, idx) => d.classList.toggle('on', idx === i));
    document.getElementById('cur').textContent = i + 1;
    document.getElementById('prev').disabled = i === 0;
    document.getElementById('next').disabled = i === slides.length - 1;
  }}
  document.getElementById('prev').onclick = () => {{ i = Math.max(0, i - 1); render(); }};
  document.getElementById('next').onclick = () => {{ i = Math.min(slides.length - 1, i + 1); render(); }};
  render();
</script>
"""

SLIDE_TEMPLATE = """  <div class="slide{active}">
    <h1>{title}</h1>
    <p>{body}</p>
  </div>
"""


def parse_slides(markdown: str):
    blocks = re.split(r"^## 슬라이드: ", markdown, flags=re.MULTILINE)[1:]
    slides = []
    for block in blocks:
        title, _, body = block.partition("\n")
        slides.append((title.strip(), body.strip()))
    return slides


def render_body(slides) -> str:
    html_slides = "".join(
        SLIDE_TEMPLATE.format(active=" active" if idx == 0 else "", title=title, body=body)
        for idx, (title, body) in enumerate(slides)
    )
    dots = "".join(f'<span class="{"on" if idx == 0 else ""}"></span>' for idx in range(len(slides)))
    return BODY_TEMPLATE.format(slides=html_slides, dots=dots, total=len(slides))


def main() -> None:
    markdown = SOURCE.read_text(encoding="utf-8")
    slides = parse_slides(markdown)
    body = render_body(slides)

    standalone = (
        "<!doctype html>\n<html lang=\"ko\">\n<head>\n"
        "<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n"
        f"{HEAD_EXTRA}</head>\n<body>\n{body}</body>\n</html>\n"
    )
    (OUT_DIR / "index.html").write_text(standalone, encoding="utf-8")

    fragment = (
        "<meta name=\"claude:viewport-fit-sides\" content=\"cover\">\n"
        f"{HEAD_EXTRA}{body}"
    )
    (OUT_DIR / "fragment.html").write_text(fragment, encoding="utf-8")

    print(f"wrote index.html and fragment.html ({len(slides)} slides)")


if __name__ == "__main__":
    main()
