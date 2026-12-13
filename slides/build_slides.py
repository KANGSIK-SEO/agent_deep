"""Turns output/grandma_version.md into a simple, big-font HTML slide deck."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "output" / "grandma_version.md"
TARGET = Path(__file__).resolve().parent / "index.html"

TEMPLATE = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>자동미분 엔진, 쉽게 설명</title>
<style>
  :root {{ color-scheme: light; }}
  body {{
    margin: 0; min-height: 100vh; display: flex; flex-direction: column;
    align-items: center; justify-content: center; background: #fdf6ec;
    font-family: "Apple SD Gothic Neo", "Malgun Gothic", sans-serif;
    padding: 24px; box-sizing: border-box;
  }}
  .deck {{ width: 100%; max-width: 640px; }}
  .slide {{
    display: none; background: #ffffff; border-radius: 20px;
    padding: 40px 32px; box-shadow: 0 10px 30px rgba(0,0,0,0.08);
    text-align: center;
  }}
  .slide.active {{ display: block; }}
  .slide h1 {{ font-size: 28px; line-height: 1.4; color: #7a4a1f; margin: 0 0 20px; }}
  .slide p {{ font-size: 20px; line-height: 1.7; color: #333; margin: 0; }}
  .nav {{ display: flex; justify-content: space-between; align-items: center; margin-top: 24px; gap: 16px; }}
  button {{
    font-size: 18px; padding: 12px 24px; border-radius: 12px; border: none;
    background: #e8a33d; color: white; cursor: pointer;
  }}
  button:disabled {{ background: #e6d6c0; cursor: default; }}
  .counter {{ font-size: 16px; color: #999; }}
</style>
</head>
<body>
<div class="deck">
{slides}
  <div class="nav">
    <button id="prev">이전</button>
    <span class="counter"><span id="cur">1</span> / {total}</span>
    <button id="next">다음</button>
  </div>
</div>
<script>
  const slides = Array.from(document.querySelectorAll('.slide'));
  let i = 0;
  function render() {{
    slides.forEach((s, idx) => s.classList.toggle('active', idx === i));
    document.getElementById('cur').textContent = i + 1;
    document.getElementById('prev').disabled = i === 0;
    document.getElementById('next').disabled = i === slides.length - 1;
  }}
  document.getElementById('prev').onclick = () => {{ i = Math.max(0, i - 1); render(); }};
  document.getElementById('next').onclick = () => {{ i = Math.min(slides.length - 1, i + 1); render(); }};
  render();
</script>
</body>
</html>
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


def main() -> None:
    markdown = SOURCE.read_text(encoding="utf-8")
    slides = parse_slides(markdown)
    html_slides = "".join(
        SLIDE_TEMPLATE.format(active=" active" if idx == 0 else "", title=title, body=body)
        for idx, (title, body) in enumerate(slides)
    )
    TARGET.write_text(
        TEMPLATE.format(slides=html_slides, total=len(slides)), encoding="utf-8"
    )
    print(f"wrote {TARGET} ({len(slides)} slides)")


if __name__ == "__main__":
    main()
