#!/usr/bin/env python3
"""Generate the FIELD 00 / 05 hero card (dark + light).

Usage: python3 scripts/generate-hero.py
Outputs: assets/hero-dark.svg, assets/hero-light.svg
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

MONO = 'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace'
SANS = ('-apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", '
        '"Hiragino Sans GB", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif')

THEMES = {
    "dark": {
        "label": "dark",
        "bg": "#121311", "panel": "#1b1d1a", "soft": "#242721",
        "ink": "#f2f0e9", "muted": "#a5a99d", "line": "#343830",
        "coral": "#ef6b54", "green": "#a7be58", "cyan": "#68bfb8", "yellow": "#e6be57",
        "coral_ink": "#ef6b54", "border": "#343830",
    },
    "light": {
        "label": "light",
        "bg": "#efeee8", "panel": "#f9f7f1", "soft": "#e4e3db",
        "ink": "#161a16", "muted": "#5f665c", "line": "#c9ccc2",
        "coral": "#c7503d", "green": "#55662a", "cyan": "#1c6a65", "yellow": "#b27d18",
        "coral_ink": "#a83c2b", "border": "#a8ada0",
    },
}

TITLE = "LIN YF — FIELD 00 / 05 · ACTIVE PROFILE"
DESC = ("Terminal-styled index card on a dark hairline grid. Top band: FIELD 00 / 05 and a green "
        "ACTIVE PROFILE dot. Headline: LIN in bone white and YF in coral, set in large mono type. "
        "Tagline: RESEARCH · CODE · EVERYDAY. 厦门大学 · AI Agents · 学术写作工具 · 计算机视觉. "
        "Terminal panel reads: lin@lab ~ % whoami → lin · field 00 · active; "
        "lin@lab ~ % ls fields/ → 01 agents · 02 systems, 03 writing · 04 reading, 05 life. "
        "Footer: UTC+8 · UPDATED 2026.12 and ↗ linyeegiong.github.io.")


def typed(text: str, x: int, y: int, start: float, step: float, size: int,
          cls: str = "", fill: str = "", width_chars: bool = True) -> str:
    """Per-character reveal (CSS opacity only, no SMIL/JS)."""
    klass = f'mono {cls}'.strip()
    prefix = f'<text class="{klass}" x="{x}" y="{y}" font-size="{size}" fill="{fill}"'
    # exact-length command so the terminal grid stays aligned across system mono fonts
    if width_chars:
        prefix += f' textLength="{round(len(text) * size * 0.6, 1)}" lengthAdjust="spacing"'
    out = [prefix + ' xml:space="preserve">']
    for i, ch in enumerate(text):
        delay = start + i * step
        glyph = "&#160;" if ch == " " else escape(ch)
        out.append(f'<tspan class="ch" style="--d:{delay:.2f}s">{glyph}</tspan>')
    out.append("</text>")
    return "".join(out)


def build(theme: dict) -> str:
    t = theme
    # ---- typed terminal commands -------------------------------------------------
    whoami = typed("whoami", 994, 158, 0.90, 0.07, 17, cls="cmd")
    ls = typed("ls fields/", 994, 224, 2.00, 0.07, 17, cls="cmd")

    # ---- field list (output of ls) ----------------------------------------------
    def field_line(y: int, num: str, rest: str, delay: float) -> str:
        return (
            f'<text class="mono reveal" style="--d:{delay:.2f}s" x="872" y="{y}" '
            f'font-size="17" letter-spacing="0">'
            f'<tspan fill="{t["cyan"]}">{escape(num)}</tspan>'
            f'<tspan fill="{t["muted"]}">{escape(rest)}</tspan></text>'
        )

    # ---- chips -------------------------------------------------------------------
    chips = []
    cx = 72
    for label in ("AGENT SYSTEMS", "ACADEMIC WRITING", "COMPUTER VISION"):
        w = round(len(label) * (14 * 0.6 + 1.12) + 28)
        chips.append(
            f'<g class="reveal" style="--d:1.05s">'
            f'<rect x="{cx}" y="321" width="{w}" height="28" fill="none" stroke="{t["line"]}"/>'
            f'<text class="mono" x="{cx + 14}" y="340" font-size="14" letter-spacing=".08em" '
            f'fill="{t["muted"]}">{escape(label)}</text></g>'
        )
        cx += w + 10
    chips_svg = "".join(chips)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 420" width="1280" height="420" role="img" aria-labelledby="hero-title hero-desc" data-theme="{t["label"]}">
  <title id="hero-title">{escape(TITLE)}</title>
  <desc id="hero-desc">{escape(DESC)}</desc>
  <style>
    .mono{{font-family:{MONO}}}
    .sans{{font-family:{SANS}}}
    .meta{{font-family:{MONO};font-size:17px;letter-spacing:.14em}}
    .reveal{{animation:reveal .55s cubic-bezier(.2,.8,.2,1) both;animation-delay:var(--d,0s)}}
    @keyframes reveal{{from{{opacity:0}}to{{opacity:1}}}}
    .ch{{animation:ch .015s linear both;animation-delay:var(--d,0s)}}
    @keyframes ch{{from{{opacity:0}}to{{opacity:1}}}}
    .cur{{animation:blink 1.06s step-end infinite}}
    @keyframes blink{{0%,49.9%{{opacity:1}}50%,100%{{opacity:0}}}}
    .halo{{transform-box:fill-box;transform-origin:center;animation:halo 2.4s ease-out infinite}}
    @keyframes halo{{0%{{transform:scale(1);opacity:.55}}100%{{transform:scale(3);opacity:0}}}}
    .swipe{{transform-box:fill-box;transform-origin:left center;animation:swipe .5s cubic-bezier(.2,.8,.2,1) .45s both}}
    @keyframes swipe{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
    .g1{{opacity:0;animation:glitch1 12s step-end 4s infinite}}
    .g2{{opacity:0;animation:glitch2 12s step-end 4s infinite}}
    @keyframes glitch1{{0%,92%{{opacity:0}}92.4%{{opacity:.9}}93%{{opacity:.35}}93.8%{{opacity:0}}100%{{opacity:0}}}}
    @keyframes glitch2{{0%,92.2%{{opacity:0}}92.6%{{opacity:.8}}93.2%{{opacity:.3}}94%{{opacity:0}}100%{{opacity:0}}}}
    @media (prefers-reduced-motion: reduce){{
      .reveal,.ch,.swipe{{animation:none !important}}
      .cur,.halo,.g1,.g2{{animation:none !important}}
      .halo,.g1,.g2{{opacity:0 !important}}
    }}
  </style>

  <!-- card frame -->
  <rect x="0.5" y="0.5" width="1279" height="419" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1"/>
  <line x1="0.5" y1="64" x2="1279.5" y2="64" stroke="{t["line"]}" stroke-width="1"/>
  <line x1="0.5" y1="356" x2="1279.5" y2="356" stroke="{t["line"]}" stroke-width="1"/>
  <line x1="320" y1="64" x2="320" y2="356" stroke="{t["line"]}" stroke-width="1" opacity=".5"/>
  <line x1="828" y1="64" x2="828" y2="356" stroke="{t["line"]}" stroke-width="1" opacity=".5"/>

  <!-- top band -->
  <text class="mono" x="72" y="42" font-size="17" letter-spacing=".14em" fill="{t["cyan"]}">FIELD 00 / 05</text>
  <g>
    <circle class="halo" cx="1018" cy="36" r="4" fill="{t["green"]}"/>
    <circle cx="1018" cy="36" r="4" fill="{t["green"]}"/>
    <text class="mono" x="1208" y="42" font-size="17" letter-spacing=".14em" text-anchor="end" fill="{t["muted"]}">ACTIVE PROFILE</text>
  </g>

  <!-- headline lockup: LIN + YF (glitch ghosts are decorative, hidden from AT) -->
  <g aria-hidden="true">
    <text class="mono g1" x="67" y="200" font-size="112" font-weight="800" fill="{t["cyan"]}" textLength="202" lengthAdjust="spacing">LIN</text>
    <text class="mono g1" x="287" y="200" font-size="112" font-weight="800" fill="{t["cyan"]}" textLength="134" lengthAdjust="spacing">YF</text>
    <text class="mono g2" x="77" y="200" font-size="112" font-weight="800" fill="{t["coral"]}" textLength="202" lengthAdjust="spacing">LIN</text>
    <text class="mono g2" x="297" y="200" font-size="112" font-weight="800" fill="{t["coral"]}" textLength="134" lengthAdjust="spacing">YF</text>
  </g>
  <text class="mono reveal" style="--d:.10s" x="72" y="200" font-size="112" font-weight="800" fill="{t["ink"]}" textLength="202" lengthAdjust="spacing">LIN</text>
  <text class="mono reveal" style="--d:.24s" x="292" y="200" font-size="112" font-weight="800" fill="{t["coral"]}" textLength="134" lengthAdjust="spacing">YF</text>
  <rect class="swipe" x="72" y="222" width="96" height="3" fill="{t["coral"]}"/>

  <text class="mono reveal" style="--d:.55s" x="72" y="266" font-size="17" letter-spacing=".18em" fill="{t["muted"]}">RESEARCH · CODE · EVERYDAY</text>
  <text class="sans reveal" style="--d:.68s" x="72" y="302" font-size="20" fill="{t["ink"]}" opacity=".92">厦门大学 · AI Agents · 学术写作工具 · 计算机视觉</text>
  {chips_svg}

  <!-- terminal panel -->
  <g class="reveal" style="--d:.42s">
    <rect x="852" y="100" width="356" height="228" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="1"/>
    <line x1="852" y1="128" x2="1208" y2="128" stroke="{t["line"]}" stroke-width="1"/>
    <text class="mono" x="872" y="119" font-size="13" letter-spacing=".12em" fill="{t["muted"]}">SESSION 01</text>
    <text class="mono" x="1188" y="119" font-size="13" letter-spacing=".12em" text-anchor="end" fill="{t["cyan"]}">field 00</text>
  </g>
  <text class="mono" x="872" y="158" font-size="17" fill="{t["cyan"]}">lin@lab ~ %</text>
  {whoami}
  <text class="mono reveal" style="--d:1.48s" x="872" y="188" font-size="17" fill="{t["muted"]}">lin · field 00 · <tspan fill="{t["green"]}">active</tspan></text>
  <text class="mono" x="872" y="224" font-size="17" fill="{t["cyan"]}">lin@lab ~ %</text>
  {ls}
  {field_line(254, "01", " agents · 02 systems", 2.95)}
  {field_line(280, "03", " writing · 04 reading", 3.08)}
  {field_line(306, "05", " life", 3.21)}
  <rect class="cur" x="950" y="291" width="10" height="18" fill="{t["ink"]}"/>

  <!-- bottom band -->
  <text class="mono reveal" style="--d:.78s" x="72" y="392" font-size="15" letter-spacing=".14em" fill="{t["muted"]}">UTC+8 · UPDATED 2026.12</text>
  <text class="mono reveal" style="--d:.86s" x="1208" y="392" font-size="15" letter-spacing=".04em" text-anchor="end" fill="{t["coral_ink"]}">↗ linyeegiong.github.io</text>
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        out = ASSETS / f"hero-{name}.svg"
        out.write_text(build(theme), encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
