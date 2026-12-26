"""Rebuild the active SVG panels and theme previews adapted from Gh0st2222's MIT template."""

import json
import math
from pathlib import Path

import update_profile as up

ROOT = Path(__file__).resolve().parent.parent
PROFILE = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))
FONT_STACK = up.FONT_STACK


def P(key: str) -> str:
    return str(PROFILE[key])


def typing_clip(clip_id: str, x: float, y: float, h: float, text: str, char_w: float, dur: float, start: float, end: float) -> str:
    n = max(1, len(text))
    kt = ["0.0"]
    vals = ["0"]
    width = 0.0
    for i, char in enumerate(text, 1):
        t = start + (end - start) * (i / n)
        width += char_w if char.isascii() else 16.5
        w = round(width + (6 if i == n else 0), 1)
        kt.append(f"{t / dur:.5f}")
        vals.append(f"{w}")
    return (
        f'<clipPath id="{clip_id}"><rect x="{x}" y="{y}" width="0" height="{h}">'
        f'<animate attributeName="width" calcMode="discrete" dur="{dur}s" repeatCount="indefinite" '
        f'keyTimes="{";".join(kt)}" values="{";".join(vals)}"/></rect></clipPath>'
    )


def render_header(t: dict[str, str]) -> str:
    name = up.esc(P("display_name"))
    name_fs = min(88, max(28, int(470 / max(1, len(P("display_name"))) / 0.61)))
    name_w = min(470, int(len(P("display_name")) * 0.61 * name_fs))
    # Subtle animated scrolling horizontal perspective lines (horizon y=268, bottom y=336)
    h_lines = []
    for k in range(6):
        begin = f"{-k * 0.55:.2f}s"
        h_lines.append(
            f'<line x1="0" y1="268" x2="1000" y2="268" stroke="{t["grid"]}" stroke-opacity="0">'
            f'<animate attributeName="y1" values="268;271;279;294;316;338" dur="3.3s" begin="{begin}" repeatCount="indefinite"/>'
            f'<animate attributeName="y2" values="268;271;279;294;316;338" dur="3.3s" begin="{begin}" repeatCount="indefinite"/>'
            f'<animate attributeName="stroke-opacity" values="0.08;0.34;0.42;0.38;0.24;0" dur="3.3s" begin="{begin}" repeatCount="indefinite"/>'
            f'</line>'
        )
    # Perspective radial lines
    v_lines = []
    for vx in range(220, 790, 20):
        bx = 500 + (vx - 500) * 5.8
        v_lines.append(
            f'<line x1="{vx}" y1="268" x2="{bx:.0f}" y2="338" stroke="{t["grid"]}" stroke-opacity=".26"/>'
        )

    # Iconic Serial Experiments Lain power-line poles & overhead wires on silhouette horizon
    poles = (
        f'<g stroke="{t["accent2"]}" stroke-opacity=".14" fill="none">'
        # Left distant pole
        f'<path d="M118 268V158M94 172h48M100 186h36" stroke-width="2"/>'
        # Right near pole (framed behind reticle)
        f'<path d="M936 268V96M902 114h68M908 134h56M916 154h40" stroke-width="2.2"/>'
        # Far center-left pole
        f'<path d="M640 268V204M626 214h28" stroke-width="1.4"/>'
        # Sweeping catenary wires connecting the wired sky
        f'<path d="M-20 156 Q50 180 118 172 Q380 232 640 214 Q790 198 936 114 Q975 104 1020 118" stroke-width="1"/>'
        f'<path d="M-20 170 Q50 196 118 186 Q380 244 640 214 Q790 216 936 134 Q975 122 1020 140" stroke-width="0.9"/>'
        f'<path d="M118 172 Q520 202 936 154" stroke-width="0.7" stroke-opacity=".1"/>'
        f'</g>'
    )

    # Floating subtle signal particles / digital rain specks
    particles = []
    specs = [
        (46, 52, 2.2, "6s", "0s"),
        (174, 88, 1.8, "7.5s", "1.2s"),
        (312, 40, 1.6, "5.8s", "0.7s"),
        (468, 72, 2.0, "8.2s", "2.1s"),
        (590, 56, 1.5, "6.4s", "3.0s"),
        (686, 108, 1.9, "7.1s", "0.4s"),
        (742, 64, 1.6, "5.4s", "1.8s"),
        (960, 74, 2.2, "6.9s", "2.5s"),
        (256, 228, 1.6, "7.8s", "0.9s"),
        (612, 232, 1.8, "6.2s", "1.6s"),
    ]
    for px, py, pr, dur, beg in specs:
        particles.append(
            f'<circle cx="{px}" cy="{py}" r="{pr}" fill="{t["accent"]}" opacity="0">'
            f'<animate attributeName="opacity" values="0;0.55;0" dur="{dur}" begin="{beg}" repeatCount="indefinite"/>'
            f'<animate attributeName="cy" values="{py};{py - 28};{py - 56}" dur="{dur}" begin="{beg}" repeatCount="indefinite"/>'
            f'</circle>'
        )

    # Reticle degree tick marks
    ticks = []
    for deg in range(0, 360, 15):
        r1 = 104 if deg % 45 == 0 else 108
        r2 = 114
        rad = math.radians(deg)
        x1, y1 = r1 * math.cos(rad), r1 * math.sin(rad)
        x2, y2 = r2 * math.cos(rad), r2 * math.sin(rad)
        ticks.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{t["accent"]}" stroke-opacity="{"0.75" if deg % 45 == 0 else "0.28"}" stroke-width="{"1.5" if deg % 45 == 0 else "1"}"/>'
        )

    ticker = "关上这扇门，打开下一个世界  //  无论身在何处，我们始终相连  //  此时此刻  //  关上这扇门，打开下一个世界  //  无论身在何处，我们始终相连  //  此时此刻  //  "
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 370" width="1000" height="370" role="img" aria-label="{name} · 连线世界">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{t["bg0"]}"/>
    <stop offset="0.72" stop-color="{t["bg1"]}"/>
    <stop offset="1" stop-color="{t["bg0"]}"/>
  </linearGradient>
  <radialGradient id="sun" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="{t["glow"]}" stop-opacity="{t["sun_opacity"]}"/>
    <stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="band" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/>
    <stop offset=".5" stop-color="#fff" stop-opacity=".075"/>
    <stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".36"/></pattern>
  <clipPath id="frame"><rect width="1000" height="370" rx="10"/></clipPath>
  <filter id="glow" x="-25%" y="-40%" width="150%" height="180%">
    <feGaussianBlur stdDeviation="3.6" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
</defs>
<style>
  text{{font-family:{FONT_STACK}}}
  .t{{animation-duration:5s;animation-iteration-count:infinite;animation-timing-function:steps(1,end)}}
  .r{{animation-name:gr}}.c{{animation-name:gc}}.m{{animation-name:gm}}.s{{animation-name:gs}}
  @keyframes gr{{0%,88%,100%{{transform:translate(-3px,0)}}89%{{transform:translate(-16px,3px)}}91%{{transform:translate(9px,-3px)}}93%{{transform:translate(-7px,1px)}}95%{{transform:translate(-3px,0)}}}}
  @keyframes gc{{0%,88%,100%{{transform:translate(3px,0)}}89%{{transform:translate(16px,-3px)}}91%{{transform:translate(-9px,3px)}}93%{{transform:translate(7px,-1px)}}95%{{transform:translate(3px,0)}}}}
  @keyframes gm{{0%,88%,100%{{transform:translate(0,0)}}90%{{transform:translate(4px,0)}}92%{{transform:translate(-4px,0)}}}}
  @keyframes gs{{0%,88%,94%,100%{{opacity:0}}89%{{opacity:0.8;transform:translate(-18px,0)}}91%{{opacity:0.6;transform:translate(22px,0)}}93%{{opacity:0.35;transform:translate(-8px,0)}}}}
</style>

<g clip-path="url(#frame)">
  <rect width="1000" height="370" fill="url(#bg)"/>
  <circle cx="818" cy="158" r="225" fill="url(#sun)"/>
  {poles}
  {''.join(particles)}

  <!-- Scrolling perspective synthwave floor -->
  <g>{''.join(h_lines)}{''.join(v_lines)}</g>
  <line x1="0" y1="268" x2="1000" y2="268" stroke="{t["accent"]}" stroke-width="1.6" filter="url(#glow)"/>

  <!-- Layer 07 rotating telemetry reticle -->
  <g transform="translate(818 158)">
    <g>{''.join(ticks)}<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="90s" repeatCount="indefinite"/></g>
    <circle r="96" fill="none" stroke="{t["accent"]}" stroke-opacity=".5" stroke-dasharray="2 8">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="55s" repeatCount="indefinite"/>
    </circle>
    <circle r="76" fill="none" stroke="{t["accent2"]}" stroke-opacity=".8" stroke-width="2" stroke-dasharray="36 12 4 12">
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="24s" repeatCount="indefinite"/>
    </circle>
    <circle r="54" fill="none" stroke="{t["accent"]}" stroke-opacity=".42" stroke-width="1.5"/>
    <g>
      <circle cx="76" cy="0" r="3.6" fill="{t["accent2"]}" filter="url(#glow)"/>
      <circle cx="-96" cy="0" r="2.6" fill="{t["accent"]}"/>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="12s" repeatCount="indefinite"/>
    </g>
    <line x1="-118" y1="0" x2="118" y2="0" stroke="{t["accent"]}" stroke-opacity=".2"/>
    <line x1="0" y1="-118" x2="0" y2="118" stroke="{t["accent"]}" stroke-opacity=".2"/>
    <text y="-16" text-anchor="middle" font-size="10" letter-spacing="4" fill="{t["muted"]}">层级</text>
    <text y="22" text-anchor="middle" font-size="40" font-weight="800" fill="#ffffff" fill-opacity=".95">07</text>
    <text y="39" text-anchor="middle" font-size="8.5" letter-spacing="2.5" fill="{t["accent2"]}" fill-opacity=".8">节点 0x22</text>
  </g>

  <!-- Top HUD bar -->
  <text x="28" y="34" font-size="11.5" letter-spacing="2" fill="{t["muted"]}">NAVI://{up.esc(P("username").upper())}  <tspan fill="{t["accent2"]}" fill-opacity=".6">::  COPLAND OS v7.4</tspan></text>
  <text x="774" y="34" font-size="11.5" letter-spacing="2" fill="{t["muted"]}">层级 07</text>
  <circle cx="866" cy="30" r="4" fill="{t["glow"]}" filter="url(#glow)">
    <animate attributeName="opacity" values="1;0.15;1" dur="1.4s" repeatCount="indefinite"/>
  </circle>
  <text x="878" y="34" font-size="11.5" letter-spacing="2" fill="{t["accent"]}">在线</text>

  <!-- Eyebrow + Glitch hero name -->
  <text x="60" y="96" font-size="14" letter-spacing="7" fill="{t["accent2"]}">// 连线世界</text>

  <g font-size="{name_fs}" font-weight="800" letter-spacing="1">
    <text class="t r" x="56" y="180" fill="{t["glitch_a"]}" fill-opacity=".9">{name}</text>
    <text class="t c" x="56" y="180" fill="{t["glitch_b"]}" fill-opacity=".88" filter="url(#glow)">{name}</text>
    <text class="t m" x="56" y="180" fill="{t["text_hi"]}">{name}</text>
  </g>
  <!-- Horizontal slice glitch artifacts -->
  <rect class="t s" x="56" y="132" width="{name_w}" height="5" fill="{t["accent2"]}"/>
  <rect class="t s" x="88" y="160" width="{int(name_w * 0.8)}" height="3" fill="{t["accent"]}"/>

  <!-- Subtitle + blinking cursor (always legible on frame 0) -->
  <text x="60" y="218" font-size="22" fill="{t["accent"]}" xml:space="preserve">&gt; 此时此刻。</text>
  <rect x="204" y="199" width="11" height="22" fill="{t["accent"]}">
    <animate attributeName="opacity" calcMode="discrete" dur="1.1s" repeatCount="indefinite"
      keyTimes="0;0.5" values="1;0"/>
  </rect>
  <text x="60" y="246" font-size="13.5" fill="{t["muted"]}" letter-spacing="1">{up.esc(P("tagline"))}  ·  {up.esc(P("contact"))}</text>

  <!-- CRT scanlines + sweep band -->
  <rect width="1000" height="370" fill="url(#scan)"/>
  <rect width="1000" height="72" y="-72" fill="url(#band)">
    <animate attributeName="y" from="-72" to="370" dur="5.2s" repeatCount="indefinite"/>
  </rect>

  <!-- Scrolling ticker -->
  <rect y="338" width="1000" height="32" fill="{t["bg0"]}"/>
  <line x1="0" y1="338.5" x2="1000" y2="338.5" stroke="{t["border"]}" stroke-opacity=".75"/>
  <g font-size="11" letter-spacing="1" fill="{t["muted"]}">
    <animateTransform attributeName="transform" type="translate" from="0 0" to="-1100 0" dur="34s" repeatCount="indefinite"/>
    <text x="0" y="358" textLength="1100" lengthAdjust="spacing" xml:space="preserve">{ticker}</text>
    <text x="1100" y="358" textLength="1100" lengthAdjust="spacing" xml:space="preserve">{ticker}</text>
  </g>
</g>
<rect x=".75" y=".75" width="998.5" height="368.5" rx="10" fill="none" stroke="{t["border"]}" stroke-opacity=".9" stroke-width="1.5"/>
<path d="M16 40V16h24M984 40V16H960" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-opacity=".85"/>
</svg>'''


def render_terminal(t: dict[str, str]) -> str:
    dur = 18.0
    lines = [
        ("l0", 92, "$ ", "whoami", 0.005, 0.035),
        ("l1", 124, "", f"{P('alias')} // {P('tagline')}", 0.04, 0.10),
        ("l2", 156, "$ ", "cat profile.conf", 0.11, 0.15),
        ("l3", 188, "仓库可见性 ........ ", P("status"), 0.16, 0.21),
        ("l4", 220, "$ ", "./connect --layer 07", 0.22, 0.265),
        ("l5", 252, "&gt; 建立连接 ................ ", "[ OK ]", 0.275, 0.33),
        ("l6", 284, "&gt; 身份验证 ................ ", "已通过", 0.34, 0.39),
        ("l7", 316, "&gt; 同步统计 ................ ", "每 12 小时", 0.40, 0.45),
        ("l8", 348, "", "此时此刻。", 0.46, 0.51),
        ("l9", 380, "$ ", "", 0.52, 0.535),
    ]
    clips = []
    for cid, y, p1, p2, s, e in lines[2:]:
        plain_text = p1.replace("&gt;", ">") + p2
        clips.append(typing_clip(cid, 44, y - 18, 26, plain_text, 10.2, dur, s * dur, e * dur))

    # Crisp symmetrical Ghost/Wired node ASCII emblem inside right pane
    neofetch = (
        f'<g transform="translate(648 76)">'
        f'<rect width="316" height="308" rx="8" fill="{t["track"]}" fill-opacity="0.38" stroke="{t["border"]}" stroke-opacity="0.45"/>'
        f'<text x="16" y="26" font-size="11" letter-spacing="2" fill="{t["accent2"]}">// NAVI 系统信息</text>'
        f'<line x1="16" y1="36" x2="300" y2="36" stroke="{t["muted"]}" stroke-opacity=".28"/>'
        f'<g font-size="12.5" fill="{t["accent"]}" xml:space="preserve">'
        f'<text x="158" y="68" text-anchor="middle">  .--------.  </text>'
        f'<text x="158" y="84" text-anchor="middle"> /  ^    ^  \\ </text>'
        f'<text x="158" y="100" text-anchor="middle">|   o    o   |</text>'
        f'<text x="158" y="116" text-anchor="middle">|     __     |</text>'
        f'<text x="158" y="132" text-anchor="middle">|  /\\/\\/\\/\\  |</text>'
        f'<text x="158" y="148" text-anchor="middle"> \'-\' \'--\' \'-\' </text>'
        f'</g>'
        f'<line x1="16" y1="166" x2="300" y2="166" stroke="{t["muted"]}" stroke-opacity=".25"/>'
        f'<g font-size="12">'
        f'<text x="20" y="192" fill="{t["muted"]}">系统</text><text x="116" y="192" fill="{t["text_hi"]}" font-weight="700">wired-os 7.4</text>'
        f'<text x="20" y="216" fill="{t["muted"]}">主机</text><text x="116" y="216" fill="{t["text_hi"]}" font-weight="700">{up.esc(P("display_name"))}</text>'
        f'<text x="20" y="240" fill="{t["muted"]}">加入时间</text><text x="116" y="240" fill="{t["accent2"]}" font-weight="700">{up.esc(P("since"))} 年</text>'
        f'<text x="20" y="264" fill="{t["muted"]}">贡献</text><text x="116" y="264" fill="{t["accent"]}" font-weight="700">见贡献统计</text>'
        f'<text x="20" y="288" fill="{t["muted"]}">语言</text><text x="116" y="288" fill="{t["text"]}">见编程语言分布</text>'
        f'</g>'
        f'</g>'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 442" width="1000" height="442" role="img" aria-label="终端 · {up.esc(P("alias"))}, {up.esc(P("tagline"))}，{up.esc(P("status"))}仓库，含匿名私密贡献">
<defs>
  <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".28"/></pattern>
  {''.join(clips)}
</defs>
<style>text{{font-family:{FONT_STACK}}}</style>

<rect x=".75" y=".75" width="998.5" height="440.5" rx="10" fill="{t["card_bg"]}" stroke="{t["border"]}" stroke-opacity=".9" stroke-width="1.5"/>
<path d="M.75 44V11.5Q.75 .75 11.5 .75H988.5Q999.25 .75 999.25 11.5V44Z" fill="{t["bar_bg"]}"/>
<line x1="1" y1="44" x2="999" y2="44" stroke="{t["border"]}" stroke-opacity=".5"/>
<circle cx="28" cy="22" r="5.8" fill="{t["glow"]}"/>
<circle cx="49" cy="22" r="5.8" fill="{t["muted"]}" fill-opacity=".6"/>
<circle cx="70" cy="22" r="5.8" fill="{t["accent"]}" fill-opacity=".85"/>
<text x="500" y="27" text-anchor="middle" font-size="13" fill="{t["muted"]}" letter-spacing="1.2">{up.esc(P("username").lower())}@wired: ~ [层级 07]</text>
<text x="974" y="27" text-anchor="end" font-size="11" fill="{t["accent2"]}" fill-opacity=".75">zsh</text>

<text x="44" y="92" font-size="16.5" xml:space="preserve"><tspan fill="{t["glow"]}">$ </tspan><tspan fill="{t["text_hi"]}">whoami</tspan></text>
<text x="44" y="124" font-size="16.5" xml:space="preserve"><tspan fill="{t["accent2"]}">{up.esc(P("alias"))} // {up.esc(P("tagline"))}</tspan></text>
<g clip-path="url(#l2)"><text x="44" y="156" font-size="16.5" xml:space="preserve"><tspan fill="{t["glow"]}">$ </tspan><tspan fill="{t["text_hi"]}">cat profile.conf</tspan></text></g>
<g clip-path="url(#l3)"><text x="44" y="188" font-size="16.5" xml:space="preserve"><tspan fill="{t["muted"]}">仓库可见性 ........ </tspan><tspan fill="{t["accent"]}" font-weight="700">{up.esc(P("status"))}</tspan></text></g>
<g clip-path="url(#l4)"><text x="44" y="220" font-size="16.5" xml:space="preserve"><tspan fill="{t["glow"]}">$ </tspan><tspan fill="{t["text_hi"]}">./connect --layer 07</tspan></text></g>
<g clip-path="url(#l5)"><text x="44" y="252" font-size="16.5" xml:space="preserve"><tspan fill="{t["muted"]}">&gt; 建立连接 ................ </tspan><tspan fill="{t["accent"]}" font-weight="700">[ OK ]</tspan></text></g>
<g clip-path="url(#l6)"><text x="44" y="284" font-size="16.5" xml:space="preserve"><tspan fill="{t["muted"]}">&gt; 身份验证 ................ </tspan><tspan fill="{t["accent2"]}">已通过</tspan></text></g>
<g clip-path="url(#l7)"><text x="44" y="316" font-size="16.5" xml:space="preserve"><tspan fill="{t["muted"]}">&gt; 同步统计 ................ </tspan><tspan fill="{t["accent2"]}">每 12 小时</tspan></text></g>
<g clip-path="url(#l8)"><text x="44" y="348" font-size="16.5" xml:space="preserve"><tspan fill="{t["text_hi"]}">此时此刻。</tspan></text></g>
<g clip-path="url(#l9)"><text x="44" y="380" font-size="16.5" xml:space="preserve"><tspan fill="{t["glow"]}">$ </tspan></text></g>
<rect x="66" y="364" width="10" height="19" fill="{t["accent"]}" opacity="0">
  <animate attributeName="opacity" calcMode="discrete" dur="18s" repeatCount="indefinite"
    keyTimes="0;0.54;0.57;0.60;0.63;0.66;0.69;0.72;0.75;0.78;0.81;0.84;0.87;0.90;0.93;0.96"
    values="0;1;0;1;0;1;0;1;0;1;0;1;0;1;0;1"/>
</rect>

{neofetch}

<!-- Bottom TTY status bar -->
<line x1="1" y1="406" x2="999" y2="406" stroke="{t["border"]}" stroke-opacity=".35"/>
<text x="24" y="428" font-size="10.5" letter-spacing="1.5" fill="{t["muted"]}">TTY0  //  127.0.0.1:0777  //  UTF-8</text>
<text x="976" y="428" text-anchor="end" font-size="10.5" letter-spacing="1.5" fill="{t["accent2"]}" fill-opacity=".8">会话已加密</text>

<rect x="1" y="45" width="998" height="396" rx="9" fill="url(#scan)"/>
</svg>'''


def render_divider(t: dict[str, str]) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 30" width="1000" height="30" role="img" aria-label="分隔线">
<defs>
  <linearGradient id="g1" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{t["accent"]}" stop-opacity="0"/>
    <stop offset=".5" stop-color="{t["accent"]}"/>
    <stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="g2" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{t["accent2"]}" stop-opacity="0"/>
    <stop offset=".5" stop-color="{t["accent2"]}"/>
    <stop offset="1" stop-color="{t["accent2"]}" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="cl"><rect x="0" y="13" width="1000" height="4"/></clipPath>
</defs>
<line x1="0" y1="15" x2="446" y2="15" stroke="{t["muted"]}" stroke-opacity=".38"/>
<line x1="554" y1="15" x2="1000" y2="15" stroke="{t["muted"]}" stroke-opacity=".38"/>
<g stroke="{t["muted"]}" stroke-opacity=".35">
  <line x1="120" y1="12" x2="120" y2="18"/><line x1="280" y1="12" x2="280" y2="18"/>
  <line x1="720" y1="12" x2="720" y2="18"/><line x1="880" y1="12" x2="880" y2="18"/>
</g>
<g clip-path="url(#cl)">
  <rect y="14" width="180" height="2" fill="url(#g1)" x="-180">
    <animate attributeName="x" from="-180" to="1000" dur="4.6s" repeatCount="indefinite"/>
  </rect>
  <rect y="14" width="120" height="2" fill="url(#g2)" x="1000">
    <animate attributeName="x" from="1000" to="-120" dur="6.2s" repeatCount="indefinite"/>
  </rect>
</g>
<path d="M460 15l11-7 11 7-11 7z" fill="none" stroke="{t["accent"]}" stroke-width="1.4"/>
<path d="M489 15l11-7 11 7-11 7z" fill="{t["accent2"]}">
  <animate attributeName="fill-opacity" values="1;.25;1" dur="2.2s" repeatCount="indefinite"/>
</path>
<path d="M518 15l11-7 11 7-11 7z" fill="none" stroke="{t["accent"]}" stroke-width="1.4"/>
</svg>'''


def render_cards(t: dict[str, str]) -> str:
    status = up.esc(P("status"))
    status_w = max(152, int(len(P("status")) * 9.6 + 40))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 242" width="1000" height="242" role="img" aria-label="个人资料与数据范围：{up.esc(P("display_name"))}, {up.esc(P("status"))}, {up.esc(P("contact"))}">
<defs>
  <linearGradient id="cbg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{t["card_bg"]}"/>
    <stop offset="1" stop-color="{t["bar_bg"]}"/>
  </linearGradient>
  <filter id="cglow" x="-30%" y="-30%" width="160%" height="160%">
    <feGaussianBlur stdDeviation="2.5" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
</defs>
<style>text{{font-family:{FONT_STACK}}}</style>

<g transform="translate(0 0)">
  <polygon points="16,0 488,0 488,218 472,234 0,234 0,16" fill="url(#cbg)" stroke="{t["border"]}" stroke-width="1.5" stroke-opacity="0.85">
    <animate attributeName="stroke-opacity" values="0.45;0.98;0.45" dur="4s" repeatCount="indefinite"/>
  </polygon>
  <text x="28" y="40" font-size="14" letter-spacing="4" font-weight="700" fill="{t["accent"]}">// 个人资料</text>
  <text x="460" y="40" text-anchor="end" font-size="10.5" letter-spacing="2" fill="{t["muted"]}">ID:0x0007</text>
  <line x1="28" y1="56" x2="460" y2="56" stroke="{t["muted"]}" stroke-opacity=".35"/>
  <text x="28" y="92" font-size="15" fill="{t["muted"]}">用户名</text>
  <text x="190" y="92" font-size="15" font-weight="700" fill="{t["text_hi"]}">{up.esc(P("display_name"))}</text>
  <text x="28" y="124" font-size="15" fill="{t["muted"]}">账号</text>
  <text x="190" y="124" font-size="15" font-weight="700" fill="{t["text"]}">{up.esc(P("alias"))}</text>
  <text x="28" y="156" font-size="15" fill="{t["muted"]}">身份</text>
  <text x="190" y="156" font-size="15" font-weight="700" fill="{t["accent2"]}">{up.esc(P("role"))}</text>
  <text x="28" y="188" font-size="15" fill="{t["muted"]}">模式</text>
  <text x="190" y="188" font-size="15" font-weight="700" fill="{t["text"]}">{up.esc(P("mode"))}</text>
  <text x="28" y="216" font-size="12" fill="{t["muted"]}">加入时间</text>
  <text x="190" y="216" font-size="12" fill="{t["accent2"]}">{up.esc(P("since"))} 年</text>
  <path d="M448 222h24" stroke="{t["accent2"]}" stroke-width="2" stroke-opacity=".75"/>
  <path d="M14 26V14h12" fill="none" stroke="{t["accent"]}" stroke-width="1.5" stroke-opacity=".7"/>
</g>

<g transform="translate(512 0)">
  <polygon points="16,0 488,0 488,218 472,234 0,234 0,16" fill="url(#cbg)" stroke="{t["border"]}" stroke-width="1.5" stroke-opacity="0.85">
    <animate attributeName="stroke-opacity" values="0.45;0.98;0.45" dur="4s" begin="1.2s" repeatCount="indefinite"/>
  </polygon>
  <text x="28" y="40" font-size="14" letter-spacing="4" font-weight="700" fill="{t["accent"]}">// 数据范围</text>
  <text x="460" y="40" text-anchor="end" font-size="10.5" letter-spacing="2" fill="{t["muted"]}">私密贡献已匿名</text>
  <line x1="28" y1="56" x2="460" y2="56" stroke="{t["muted"]}" stroke-opacity=".35"/>
  <text x="28" y="92" font-size="15" fill="{t["muted"]}">状态</text>
  <circle cx="198" cy="87" r="4.8" fill="{t["accent"]}" filter="url(#cglow)">
    <animate attributeName="opacity" values="1;.2;1" dur="1.5s" repeatCount="indefinite"/>
  </circle>
  <text x="212" y="92" font-size="15" font-weight="800" fill="{t["accent"]}">在线</text>
  <text x="28" y="124" font-size="15" fill="{t["muted"]}">层级</text>
  <text x="190" y="124" font-size="15" font-weight="700" fill="{t["text_hi"]}">07</text>
  <text x="28" y="156" font-size="15" fill="{t["muted"]}">仓库可见性</text>
  <rect x="184" y="139" width="{status_w}" height="24" rx="4" fill="{t["accent"]}" fill-opacity="0.14" stroke="{t["accent"]}" stroke-opacity="0.65"/>
  <text x="{184 + status_w // 2}" y="156" text-anchor="middle" font-size="13.5" font-weight="800" fill="{t["text_hi"]}">{status}</text>
  <text x="28" y="188" font-size="15" fill="{t["muted"]}">统计范围</text>
  <text x="190" y="188" font-size="15" font-weight="700" fill="{t["accent2"]}">{up.esc(P("contact"))}</text>
  <text x="28" y="216" font-size="12" fill="{t["muted"]}">信号</text>
  <text x="190" y="216" font-size="12" fill="{t["accent2"]}">稳定 · 低延迟</text>
  <path d="M448 222h24" stroke="{t["accent2"]}" stroke-width="2" stroke-opacity=".75"/>
  <path d="M14 26V14h12" fill="none" stroke="{t["accent"]}" stroke-width="1.5" stroke-opacity=".7"/>
</g>
</svg>'''


def render_about(t: dict[str, str]) -> str:
    about_lines = PROFILE["about"][:4]
    about_svg = []
    for i, line in enumerate(about_lines):
        y = 96 + i * 32
        parts = line.split("**")
        spans = []
        for j, part in enumerate(parts):
            if not part:
                continue
            if j % 2 == 1:
                spans.append(f'<tspan fill="{t["text_hi"]}" font-weight="700">{up.esc(part)}</tspan>')
            else:
                spans.append(f'<tspan fill="{t["text"]}">{up.esc(part)}</tspan>')
        about_svg.append(
            f'<text x="28" y="{y}" font-size="12" fill="{t["muted"]}">{i + 1:02d}</text>'
            f'<text x="64" y="{y}" font-size="18" xml:space="preserve">'
            f'<tspan fill="{t["accent"]}">&gt; </tspan>' + "".join(spans) + '</text>'
        )
    about_svg_str = "".join(about_svg)
    about_aria = up.esc(" ".join(line.replace("**", "") for line in about_lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 226" width="1000" height="226" role="img" aria-label="我的工作方式：{about_aria}">
<defs>
  <linearGradient id="abg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{t["card_bg"]}"/>
    <stop offset="1" stop-color="{t["bar_bg"]}"/>
  </linearGradient>
</defs>
<style>text{{font-family:{FONT_STACK}}}</style>
<polygon points="16,0 1000,0 1000,206 984,222 0,222 0,16" fill="url(#abg)" stroke="{t["border"]}" stroke-width="1.5" stroke-opacity="0.85">
  <animate attributeName="stroke-opacity" values="0.45;0.98;0.45" dur="4.4s" repeatCount="indefinite"/>
</polygon>
<text x="28" y="40" font-size="17" letter-spacing="3" font-weight="700" fill="{t["accent"]}">// 我的工作方式</text>
<text x="972" y="40" text-anchor="end" font-size="10.5" letter-spacing="2" fill="{t["muted"]}">共 {len(about_lines)} 条</text>
<line x1="28" y1="56" x2="972" y2="56" stroke="{t["muted"]}" stroke-opacity=".35"/>

{about_svg_str}

<path d="M960 210h24" stroke="{t["accent2"]}" stroke-width="2" stroke-opacity=".75"/>
<path d="M14 26V14h12" fill="none" stroke="{t["accent"]}" stroke-width="1.5" stroke-opacity=".7"/>
</svg>'''


def render_footer(t: dict[str, str]) -> str:
    wave = "M0 70H120L135 70L150 28L165 106L180 54L195 70H470L485 70L500 22L515 114L530 50L545 70H820L835 70L850 28L865 106L880 54L895 70H1000"
    grid_ticks = "".join(
        f'<line x1="{x}" y1="0" x2="{x}" y2="160" stroke="{t["muted"]}" stroke-opacity="0.06"/>'
        for x in range(50, 1000, 50)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 160" width="1000" height="160" role="img" aria-label="连接稳定 · 连线世界再见">
<defs>
  <linearGradient id="fbg" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{t["card_bg"]}"/>
    <stop offset="1" stop-color="{t["bg0"]}"/>
  </linearGradient>
  <filter id="glow" x="-5%" y="-50%" width="110%" height="200%">
    <feGaussianBlur stdDeviation="3.2" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="fframe"><rect width="1000" height="160" rx="10"/></clipPath>
</defs>
<style>text{{font-family:{FONT_STACK}}}</style>
<g clip-path="url(#fframe)">
  <rect width="1000" height="160" fill="url(#fbg)"/>
  {grid_ticks}
  <line x1="0" y1="70" x2="1000" y2="70" stroke="{t["muted"]}" stroke-opacity=".14" stroke-dasharray="3 5"/>
  <path d="{wave}" pathLength="1000" fill="none" stroke="{t["accent"]}" stroke-opacity=".18" stroke-width="2" stroke-linejoin="round"/>
  <path d="{wave}" pathLength="1000" fill="none" stroke="{t["accent"]}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="230 1000" filter="url(#glow)">
    <animate attributeName="stroke-dashoffset" from="230" to="-1000" dur="4.2s" repeatCount="indefinite"/>
  </path>
  <path d="{wave}" pathLength="1000" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-opacity=".75" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="60 1000">
    <animate attributeName="stroke-dashoffset" from="230" to="-1000" dur="4.2s" repeatCount="indefinite"/>
  </path>
  <text x="26" y="136" font-size="10" letter-spacing="2" fill="{t["muted"]}">协议 NAVI-7</text>
  <text x="500" y="136" text-anchor="middle" font-size="12" letter-spacing="4" fill="{t["accent2"]}">连接稳定  //  连线世界再见</text>
  <text x="974" y="136" text-anchor="end" font-size="10" letter-spacing="2" fill="{t["accent"]}">信号 100%</text>
</g>
<rect x=".75" y=".75" width="998.5" height="158.5" rx="10" fill="none" stroke="{t["border"]}" stroke-opacity=".9" stroke-width="1.5"/>
<path d="M16 144h22M962 144h22" stroke="{t["accent"]}" stroke-opacity=".45" stroke-width="1.2"/>
</svg>'''



if __name__ == "__main__":
    theme = json.loads((ROOT / "theme.json").read_text(encoding="utf-8"))
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    for render in (render_header, render_terminal, render_divider, render_cards, render_about, render_footer):
        name = render.__name__.removeprefix("render_")
        (assets / f"{name}.svg").write_text(render(theme), encoding="utf-8")

    previews = assets / "themes"
    previews.mkdir(exist_ok=True)
    for palette in json.loads((ROOT / "themes.json").read_text(encoding="utf-8")):
        target = previews / f"{palette['name']}.svg"
        target.write_text(render_header(palette), encoding="utf-8")
