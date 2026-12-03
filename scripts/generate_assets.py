"""Generate dark and light animated SVG assets for yashkoparde's GitHub profile README."""

import math
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "card": "#161b22",
        "border": "#30363d",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "subtle": "#6e7681",
        "green": "#3fb950",
        "blue": "#58a6ff",
        "cyan": "#39c5cf",
        "purple": "#a371f7",
        "gold": "#f2cc60",
        "gold_dark": "#d29922",
        "red": "#f85149",
        "pill_green_bg": "#0f2a17",
        "pill_green_bd": "#238636",
        "pill_green_tx": "#7ee787",
        "pill_blue_bg": "#0c2240",
        "pill_blue_bd": "#1f6feb",
        "pill_blue_tx": "#79c0ff",
        "pill_purple_bg": "#251a3d",
        "pill_purple_bd": "#8957e5",
        "pill_purple_tx": "#d2a8ff",
        "pill_gold_bg": "#2d1f0b",
        "pill_gold_bd": "#bb8009",
        "pill_gold_tx": "#f2cc60",
        "orb_bar": "#0d1117",
        "shine_opacity": ".55",
    },
    "light": {
        "bg": "#ffffff",
        "card": "#f6f8fa",
        "border": "#d0d7de",
        "text": "#1f2328",
        "muted": "#59636e",
        "subtle": "#818b98",
        "green": "#1a7f37",
        "blue": "#0969da",
        "cyan": "#1b7c83",
        "purple": "#8250df",
        "gold": "#e3b341",
        "gold_dark": "#bf8700",
        "red": "#cf222e",
        "pill_green_bg": "#dafbe1",
        "pill_green_bd": "#1a7f37",
        "pill_green_tx": "#116329",
        "pill_blue_bg": "#ddf4ff",
        "pill_blue_bd": "#0969da",
        "pill_blue_tx": "#0550ae",
        "pill_purple_bg": "#fbefff",
        "pill_purple_bd": "#8250df",
        "pill_purple_tx": "#6639ba",
        "pill_gold_bg": "#fff8c5",
        "pill_gold_bd": "#9a6700",
        "pill_gold_tx": "#7d4e00",
        "orb_bar": "#ffffff",
        "shine_opacity": ".55",
    },
}

FONT_SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Arial,sans-serif"
FONT_MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"


def make_hero() -> str:
    bars = []
    count = 110
    start_x = 40.0
    step = 10.18
    for i in range(count):
        x = start_x + i * step
        # Deterministic organic wave envelope
        h = (
            18.0
            + 26.0 * abs(math.sin(i * 0.19))
            + 18.0 * abs(math.cos(i * 0.37))
            + 8.0 * abs(math.sin(i * 0.71))
        )
        y = 250.0 - h / 2.0
        delay = -((i % 23) * 0.06)
        bars.append(
            f'<rect class="b" x="{x:.1f}" y="{y:.1f}" width="5" height="{h:.1f}" '
            f'rx="2.5" fill="url(#wave)" style="animation-delay:{delay:.2f}s"/>'
        )
    bars_svg = "".join(bars)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-label="Yash Koparde. Full-Stack and AI Systems Engineer: Next.js, Node.js, Python, Quantum Computing and Web3.">
<style>
.b{{transform-box:fill-box;transform-origin:center;animation:w 1.4s ease-in-out infinite}}
@keyframes w{{0%,100%{{transform:scaleY(.35)}}50%{{transform:scaleY(1)}}}}
.dot{{animation:p 1.6s ease-in-out infinite}} @keyframes p{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
.scan{{animation:s 5.5s linear infinite}} @keyframes s{{0%{{transform:translateX(-220px)}}100%{{transform:translateX(1200px)}}}}
.fade{{animation:f 1.2s ease-out both}} @keyframes f{{0%{{opacity:0;transform:translateY(8px)}}100%{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{.b,.dot,.scan,.fade{{animation:none}}}}
</style>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d1117"/><stop offset=".55" stop-color="#0c1b2e"/><stop offset="1" stop-color="#0e3a5c"/></linearGradient>
<linearGradient id="wave" gradientUnits="userSpaceOnUse" x1="0" x2="1200"><stop offset="0" stop-color="#38bdf8" stop-opacity=".15"/><stop offset=".3" stop-color="#58a6ff"/><stop offset=".7" stop-color="#3fb950"/><stop offset="1" stop-color="#3fb950" stop-opacity=".15"/></linearGradient>
<linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="#58a6ff" stop-opacity="0"/><stop offset=".5" stop-color="#58a6ff" stop-opacity=".16"/><stop offset="1" stop-color="#58a6ff" stop-opacity="0"/></linearGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#58a6ff" stroke-opacity=".07"/></pattern>
<clipPath id="c"><rect width="1200" height="320" rx="18"/></clipPath>
</defs>
<g clip-path="url(#c)">
<rect width="1200" height="320" fill="url(#bg)"/>
<rect width="1200" height="320" fill="url(#grid)"/>
<rect class="scan" y="0" width="220" height="320" fill="url(#beam)"/>
<g>{bars_svg}</g>
</g>
<rect x=".5" y=".5" width="1199" height="319" rx="18" fill="none" stroke="#58a6ff" stroke-opacity=".35"/>
<g class="fade">
<rect x="56" y="44" width="184" height="30" rx="15" fill="#58a6ff" fill-opacity=".12" stroke="#58a6ff" stroke-opacity=".5"/>
<circle class="dot" cx="76" cy="59" r="5" fill="#3fb950"/>
<text x="90" y="64" font-family="{FONT_MONO}" font-size="13" font-weight="700" fill="#79c0ff" letter-spacing="1.4">SHIPPING IN PROD</text>
<text x="54" y="142" font-family="{FONT_SANS}" font-size="72" font-weight="800" fill="#ffffff" letter-spacing="-1.5">Yash Koparde</text>
<text x="58" y="182" font-family="{FONT_SANS}" font-size="23" font-weight="500" fill="#c9d1d9">Full-Stack &amp; AI Systems Engineer <tspan fill="#58a6ff">·</tspan> Quantum &amp; Web3 <tspan fill="#3fb950">·</tspan> VTU CSE &apos;28</text>
<text x="1144" y="64" text-anchor="end" font-family="{FONT_MONO}" font-size="14" fill="#8b949e">IDEATE <tspan fill="#58a6ff">→</tspan> ARCHITECT <tspan fill="#3fb950">→</tspan> SHIP</text>
</g>
</svg>"""


def make_open_to_work(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="150" viewBox="0 0 840 150" role="img" aria-label="Open to work: Full-Stack, AI Systems and Backend Engineer roles. Next.js, React, Node.js, Python, Qiskit and Web3. yashkoparde2022@gmail.com">
<style>
.f{{font-family:{FONT_SANS}}}
.ring{{transform-box:fill-box;transform-origin:center;animation:ring 1.8s ease-out infinite}}
@keyframes ring{{0%{{opacity:.7;transform:scale(1)}}100%{{opacity:0;transform:scale(2.6)}}}}
.bar{{transform-box:fill-box;transform-origin:50% 100%;animation:eq 1.1s ease-in-out infinite}}
@keyframes eq{{0%,100%{{transform:scaleY(.35)}}50%{{transform:scaleY(1)}}}}
.glow{{animation:glow 3s ease-in-out infinite}}
@keyframes glow{{0%,100%{{opacity:.35}}50%{{opacity:.9}}}}
@media (prefers-reduced-motion:reduce){{.ring,.bar,.glow{{animation:none}}}}
</style>
<defs>
<linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['green']}"/><stop offset=".5" stop-color="{t['blue']}"/><stop offset="1" stop-color="{t['purple']}"/></linearGradient>
</defs>
<rect x="1" y="1" width="838" height="148" rx="14" fill="{t['bg']}" stroke="url(#edge)" stroke-width="2"/>
<rect class="glow" x="1" y="1" width="838" height="148" rx="14" fill="none" stroke="url(#edge)" stroke-width="1" opacity=".5"/>
<circle class="ring" cx="40" cy="42" r="7" fill="{t['green']}"/>
<circle cx="40" cy="42" r="7" fill="{t['green']}"/>
<text class="f" x="58" y="47" font-size="14" font-weight="800" letter-spacing="2" fill="{t['green']}">OPEN TO WORK</text>
<text class="f" x="58" y="47" dx="138" font-size="13" fill="{t['muted']}">· remote · internships &amp; full-time</text>
<text class="f" x="32" y="84" font-size="24" font-weight="800" fill="{t['text']}">Full-Stack, AI Systems &amp; Backend Engineer</text>
<g class="f" font-size="12" font-weight="600">
<rect x="32" y="102" width="150" height="26" rx="13" fill="{t['pill_green_bg']}" stroke="{t['pill_green_bd']}"/><text x="107" y="119" text-anchor="middle" fill="{t['pill_green_tx']}">Next.js · React · TS</text>
<rect x="190" y="102" width="158" height="26" rx="13" fill="{t['pill_blue_bg']}" stroke="{t['pill_blue_bd']}"/><text x="269" y="119" text-anchor="middle" fill="{t['pill_blue_tx']}">Node.js · Python · APIs</text>
<rect x="356" y="102" width="146" height="26" rx="13" fill="{t['pill_purple_bg']}" stroke="{t['pill_purple_bd']}"/><text x="429" y="119" text-anchor="middle" fill="{t['pill_purple_tx']}">AI &amp; Quantum · Qiskit</text>
<rect x="510" y="102" width="136" height="26" rx="13" fill="{t['pill_gold_bg']}" stroke="{t['pill_gold_bd']}"/><text x="578" y="119" text-anchor="middle" fill="{t['pill_gold_tx']}">Web3 · Docker · Cloud</text>
</g>
<g transform="translate(700 34)" fill="{t['green']}">
<rect class="bar" x="0" y="0" width="8" height="54" rx="4" style="animation-delay:0s"/>
<rect class="bar" x="16" y="0" width="8" height="54" rx="4" fill="{t['blue']}" style="animation-delay:.15s"/>
<rect class="bar" x="32" y="0" width="8" height="54" rx="4" fill="{t['purple']}" style="animation-delay:.3s"/>
<rect class="bar" x="48" y="0" width="8" height="54" rx="4" fill="{t['blue']}" style="animation-delay:.45s"/>
<rect class="bar" x="64" y="0" width="8" height="54" rx="4" style="animation-delay:.6s"/>
<rect class="bar" x="80" y="0" width="8" height="54" rx="4" fill="{t['purple']}" style="animation-delay:.75s"/>
</g>
<text class="f" x="744" y="119" text-anchor="middle" font-size="11.5" fill="{t['muted']}">yashkoparde2022@gmail.com</text>
</svg>"""


def make_achievements(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="170" viewBox="0 0 840 170" role="img" aria-label="6x hackathon winner and finalist. 1st Place IBM Qiskit Fall Fest 2026. SIH 2026 Internal Winner and Top 7 of 600 at IIM Bangalore. 500+ users in production.">
<style>
.tw{{transform-box:fill-box;transform-origin:center;animation:tw 2.4s ease-in-out infinite}}
@keyframes tw{{0%,100%{{opacity:.15;transform:scale(.6)}}50%{{opacity:1;transform:scale(1)}}}}
.sh{{animation:sh 3.2s ease-in-out infinite}}
@keyframes sh{{0%{{transform:translateX(-140px)}}60%,100%{{transform:translateX(160px)}}}}
.cup{{transform-box:fill-box;transform-origin:50% 100%;animation:bob 3s ease-in-out infinite}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-3px)}}}}
@media (prefers-reduced-motion:reduce){{.tw,.sh,.cup{{animation:none}}}}
</style>
<defs>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['gold']}"/><stop offset="1" stop-color="{t['gold_dark']}"/></linearGradient>
<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="{t['shine_opacity']}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="numclip"><text x="118" y="104" font-family="{FONT_SANS}" font-size="64" font-weight="800">6×</text></clipPath>
</defs>
<rect x="0.5" y="0.5" width="839" height="169" rx="14" fill="{t['card']}" stroke="{t['border']}"/>
<rect x="0.5" y="0.5" width="6" height="169" rx="3" fill="url(#gold)"/>
<g class="cup">
<path d="M44 46h44v22c0 16-10 28-22 28s-22-12-22-28z" fill="url(#gold)"/>
<path d="M44 52h-9c0 13 6 20 13 21M88 52h9c0 13-6 20-13 21" fill="none" stroke="{t['gold_dark']}" stroke-width="4" stroke-linecap="round"/>
<rect x="61" y="95" width="10" height="14" fill="{t['gold_dark']}"/>
<rect x="49" y="108" width="34" height="9" rx="3" fill="url(#gold)"/>
<path d="M66 58l3.5 7 7.5 1-5.5 5 1.5 7.5-7-3.8-7 3.8 1.5-7.5-5.5-5 7.5-1z" fill="{t['card']}" opacity=".55"/>
</g>
<path class="tw" d="M100 36l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" fill="{t['gold']}"/>
<path class="tw" style="animation-delay:.8s" d="M30 118l1.5 3.5 3.5 1.5-3.5 1.5-1.5 3.5-1.5-3.5-3.5-1.5 3.5-1.5z" fill="{t['gold']}"/>
<path class="tw" style="animation-delay:1.6s" d="M104 112l1.2 3 3 1.2-3 1.2-1.2 3-1.2-3-3-1.2 3-1.2z" fill="{t['blue']}"/>
<text x="118" y="104" font-family="{FONT_SANS}" font-size="64" font-weight="800" fill="url(#gold)">6×</text>
<g clip-path="url(#numclip)"><rect class="sh" x="110" y="40" width="60" height="80" fill="url(#shine)"/></g>
<text x="208" y="70" font-family="{FONT_SANS}" font-size="19" font-weight="800" fill="{t['text']}" letter-spacing="1.1">HACKATHON WINNER</text>
<text x="208" y="96" font-family="{FONT_MONO}" font-size="12" fill="{t['muted']}">ship a working demo, scale it</text>
<line x1="454" y1="30" x2="454" y2="140" stroke="{t['border']}"/>
<g font-family="{FONT_SANS}">
<rect x="472" y="28" width="348" height="34" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
<circle cx="490" cy="45" r="5" fill="{t['blue']}"/>
<text x="504" y="50" font-size="13" fill="{t['text']}"><tspan font-weight="700">1st Place</tspan> · IBM Qiskit Fall Fest &apos;26</text>
<rect x="472" y="68" width="348" height="34" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
<circle cx="490" cy="85" r="5" fill="{t['green']}"/>
<text x="504" y="90" font-size="13" fill="{t['text']}"><tspan font-weight="700">SIH &apos;26 Winner</tspan> · Top 7 IIMB · Top 100/11K+</text>
<rect x="472" y="108" width="348" height="34" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
<circle cx="490" cy="125" r="5" fill="{t['gold_dark']}"/>
<text x="504" y="130" font-size="13" fill="{t['text']}"><tspan font-weight="700">500+ users</tspan> in prod · 8-dev team lead</text>
</g>
</svg>"""


def make_divider(t: dict) -> str:
    bars = []
    for i in range(150):
        x = i * 8.0
        h = 6.0 + 17.0 * abs(math.sin(i * 0.21)) * abs(math.cos(i * 0.09))
        y = 14.0 - h / 2.0
        delay = -((i % 23) * 0.06)
        bars.append(
            f'<rect class="b" x="{x:.1f}" y="{y:.1f}" width="3" height="{h:.1f}" '
            f'rx="1.5" fill="url(#g)" style="animation-delay:{delay:.2f}s"/>'
        )
    bars_svg = "".join(bars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="28" viewBox="0 0 1200 28" role="img" aria-label="">
<style>
.b{{transform-box:fill-box;transform-origin:center;animation:w 1.4s ease-in-out infinite}}
@keyframes w{{0%,100%{{transform:scaleY(.3)}}50%{{transform:scaleY(1)}}}}
@media (prefers-reduced-motion:reduce){{.b{{animation:none}}}}
</style>
<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" x2="1200"><stop offset="0" stop-color="{t['blue']}" stop-opacity="0"/><stop offset=".5" stop-color="{t['blue']}"/><stop offset="1" stop-color="{t['green']}" stop-opacity="0"/></linearGradient></defs>
{bars_svg}
</svg>"""


def make_systems_orb(t: dict) -> str:
    bars = []
    heights = [8.0, 32.0, 28.0, 18.0, 14.0, 22.0, 26.0, 12.0, 36.0, 40.0, 24.0, 20.0, 18.0, 14.0, 8.0]
    for idx, h in enumerate(heights):
        x = 154 + idx * 8
        y = 140.0 - h / 2.0
        delay = -(idx * 0.11) % 1.1
        bars.append(
            f'<rect class="bar" x="{x}" y="{y:.1f}" width="4" height="{h:.1f}" rx="2" fill="{t["orb_bar"]}" style="animation-delay:{delay:.2f}s"/>'
        )
    bars_svg = "".join(bars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="420" height="320" viewBox="0 0 420 320" role="img" aria-label="Animated systems core orb: shipping full-stack, AI, quantum and Web3">
<style>.ring{{transform-box:fill-box;transform-origin:center;animation:ripple 3s ease-out infinite}}
@keyframes ripple{{0%{{transform:scale(.55);opacity:.85}}100%{{transform:scale(1.6);opacity:0}}}}
.core{{transform-box:fill-box;transform-origin:center;animation:breathe 2.4s ease-in-out infinite}}
@keyframes breathe{{0%,100%{{transform:scale(.94)}}50%{{transform:scale(1.04)}}}}
.bar{{transform-box:fill-box;transform-origin:center;animation:wave 1.1s ease-in-out infinite}}
@keyframes wave{{0%,100%{{transform:scaleY(.3)}}50%{{transform:scaleY(1)}}}}
.l1{{animation:swapA 6s steps(1) infinite}} .l2{{animation:swapB 6s steps(1) infinite}}
@keyframes swapA{{0%{{opacity:1}}50%{{opacity:0}}}} @keyframes swapB{{0%{{opacity:0}}50%{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{.ring,.core,.bar,.l1,.l2{{animation:none}}}}</style>
<defs><radialGradient id="g" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="{t['blue']}"/><stop offset="1" stop-color="{t['green']}"/></radialGradient></defs>
<circle class="ring" cx="210" cy="140" r="70" fill="none" stroke="{t['blue']}" stroke-width="2" style="animation-delay:0.0s"/>
<circle class="ring" cx="210" cy="140" r="70" fill="none" stroke="{t['blue']}" stroke-width="2" style="animation-delay:1.0s"/>
<circle class="ring" cx="210" cy="140" r="70" fill="none" stroke="{t['green']}" stroke-width="2" style="animation-delay:2.0s"/>
<circle class="core" cx="210" cy="140" r="66" fill="url(#g)"/>
{bars_svg}
<text class="l1" x="210" y="262" text-anchor="middle" font-family="{FONT_MONO}" font-size="13.5" fill="{t['blue']}">● shipping · Next.js · Node · FastAPI</text>
<text class="l2" x="210" y="262" text-anchor="middle" font-family="{FONT_MONO}" font-size="13.5" fill="{t['green']}">● optimizing · QAOA · TensorFlow · Web3</text>
<text x="210" y="290" text-anchor="middle" font-family="{FONT_SANS}" font-size="12.5" fill="{t['muted']}">Idea → Architecture → Production</text>
</svg>"""


def make_architecture(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="380" viewBox="0 0 840 380" role="img" aria-label="End-to-end architecture: Next.js client, Node and FastAPI API layer, PostgreSQL and Supabase data layer, plus AI/ML, Quantum QAOA and Polygon Web3 engines deployed with Docker and GitHub Actions.">
<style>.flow{{stroke-dasharray:5 6;animation:dash 1.1s linear infinite}}
@keyframes dash{{to{{stroke-dashoffset:-22}}}}
@media (prefers-reduced-motion:reduce){{.flow{{animation:none}}}}</style>
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{t['muted']}"/></marker></defs>
<rect x="0.5" y="0.5" width="839" height="379" rx="14" fill="{t['bg']}" stroke="{t['border']}"/>
<text x="24" y="30" font-family="{FONT_MONO}" font-size="12" fill="{t['muted']}" letter-spacing="1">HOW I ARCHITECT &amp; SHIP SYSTEMS · FULL-STACK + AI + QUANTUM + WEB3</text>

<rect x="24" y="118" width="122" height="68" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
<text x="85" y="147" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['text']}">CLIENT UI</text>
<text x="85" y="165" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{t['muted']}">Next.js · React · TS</text>

<rect x="176" y="118" width="126" height="68" rx="10" fill="{t['card']}" stroke="{t['blue']}" stroke-width="1.8"/>
<text x="239" y="147" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['text']}">API GATEWAY</text>
<text x="239" y="165" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{t['muted']}">Node · FastAPI · WS</text>

<line class="flow" x1="146" y1="144" x2="174" y2="144" stroke="{t['muted']}" stroke-width="1.6" marker-end="url(#ah)"/>
<line class="flow" x1="174" y1="160" x2="146" y2="160" stroke="{t['muted']}" stroke-width="1.6" marker-end="url(#ah)"/>

<rect x="332" y="56" width="484" height="236" rx="14" fill="none" stroke="{t['blue']}" stroke-dasharray="4 4" stroke-width="1.4"/>
<text x="348" y="78" font-family="{FONT_MONO}" font-size="11.5" fill="{t['blue']}" letter-spacing="1">COMPUTE, DATA &amp; VERIFICATION ENGINES</text>

<line class="flow" x1="302" y1="152" x2="348" y2="152" stroke="{t['muted']}" stroke-width="1.6" marker-end="url(#ah)"/>

<rect x="352" y="104" width="136" height="64" rx="10" fill="{t['card']}" stroke="{t['green']}" stroke-width="1.8"/>
<text x="420" y="131" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['text']}">AI / ML</text>
<text x="420" y="149" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{t['muted']}">TensorFlow · MediaPipe</text>

<rect x="506" y="104" width="138" height="64" rx="10" fill="{t['card']}" stroke="{t['purple']}" stroke-width="1.8"/>
<text x="575" y="131" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['text']}">QUANTUM</text>
<text x="575" y="149" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{t['muted']}">Qiskit · QAOA · OR-Tools</text>

<rect x="662" y="104" width="136" height="64" rx="10" fill="{t['card']}" stroke="{t['gold_dark']}" stroke-width="1.8"/>
<text x="730" y="131" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['text']}">WEB3 TRUST</text>
<text x="730" y="149" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{t['muted']}">Polygon · SHA-256</text>

<line class="flow" x1="488" y1="136" x2="504" y2="136" stroke="{t['muted']}" stroke-width="1.6" marker-end="url(#ah)"/>
<line class="flow" x1="644" y1="136" x2="660" y2="136" stroke="{t['muted']}" stroke-width="1.6" marker-end="url(#ah)"/>

<rect x="352" y="206" width="214" height="62" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
<text x="459" y="232" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['text']}">DATA &amp; STORAGE</text>
<text x="459" y="250" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{t['muted']}">PostgreSQL · Supabase · Off-chain PII</text>

<rect x="582" y="206" width="216" height="62" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
<text x="690" y="232" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['text']}">OBSERVABILITY</text>
<text x="690" y="250" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{t['muted']}">REST / WebSockets · Guardrails · Logs</text>

<line class="flow" x1="420" y1="168" x2="420" y2="204" stroke="{t['muted']}" stroke-width="1.6" marker-end="url(#ah)"/>
<line class="flow" x1="690" y1="168" x2="690" y2="204" stroke="{t['muted']}" stroke-width="1.6" marker-end="url(#ah)"/>
<path class="flow" d="M352 237 H239 V188" fill="none" stroke="{t['muted']}" stroke-width="1.6" marker-end="url(#ah)"/>

<rect x="24" y="312" width="386" height="48" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-width="1.2"/>
<text x="217" y="332" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['text']}">CI/CD &amp; CLOUD</text>
<text x="217" y="348" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{t['muted']}">Docker · GitHub Actions · Vercel · AWS / GCP</text>

<rect x="426" y="312" width="390" height="48" rx="10" fill="{t['card']}" stroke="{t['blue']}" stroke-width="1.8"/>
<text x="621" y="332" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['text']}">PRODUCTION IMPACT</text>
<text x="621" y="348" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{t['muted']}">500+ users @ Axlero · -20% load · 500-course QAOA</text>
<text x="816" y="374" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" fill="{t['subtle']}">colored borders = core domains shipped across prod &amp; hackathons</text>
</svg>"""


def make_neofetch(t: dict) -> str:
    ascii_art = [
        "                        ",
        "   ██╗   ██╗██╗  ██╗    ",
        "   ╚██╗ ██╔╝██║ ██╔╝    ",
        "    ╚████╔╝ █████╔╝     ",
        "     ╚██╔╝  ██╔═██╗     ",
        "      ██║   ██║  ██╗    ",
        "      ╚═╝   ╚═╝  ╚═╝    ",
        "   ┌────────────────┐   ",
        "   │  SYSTEMS  LAB  │   ",
        "   │  VTU · BELAGAVI│   ",
        "   └────────────────┘   ",
        "                        ",
    ]
    ascii_svg = "".join(
        f'<text x="36" y="{92.0 + idx * 18.0:.1f}" font-family="{FONT_MONO}" font-size="13.5" fill="{t["blue"]}" xml:space="preserve">{line}</text>'
        for idx, line in enumerate(ascii_art)
    )

    specs = [
        ("Role", "Full-Stack &amp; AI Systems Engineer"),
        ("Work", "Web Dev Intern @ Axlero (500+ users)"),
        ("Lead", "President @ INVICTUS · Tech Lead @ GDGoC VTU"),
        ("Edu", "B.E. CSE @ VTU (&apos;24–&apos;28) · CGPA 8.4/10"),
        ("Stack", "TypeScript · Python · C++ · Next.js · Node"),
        ("Data", "PostgreSQL · Supabase · MongoDB · MySQL"),
        ("AI/Q", "TensorFlow · MediaPipe · Qiskit (QAOA/QUBO)"),
        ("Web3", "Polygon · Smart Contracts · SHA-256 Proofs"),
        ("Infra", "Docker · GitHub Actions · Vercel · AWS / GCP"),
        ("Wins", "1st @ IBM Qiskit &apos;26 · SIH &apos;26 · Top 7 IIMB"),
        ("Contact", "yashkoparde2022@gmail.com"),
    ]
    specs_svg = "".join(
        f'<text x="316" y="{128 + idx * 21}" font-family="{FONT_MONO}" font-size="13" xml:space="preserve">'
        f'<tspan fill="{t["blue"]}" font-weight="700">{k}</tspan>'
        f'<tspan fill="{t["subtle"]}">:{" " * (9 - len(k))}</tspan>'
        f'<tspan fill="{t["text"]}">{v}</tspan></text>'
        for idx, (k, v) in enumerate(specs)
    )

    swatches = [t["card"], t["red"], t["green"], t["purple"], t["blue"], t["cyan"], t["muted"], t["text"]]
    swatch_svg = "".join(
        f'<rect x="{316 + idx * 26}" y="367" width="22" height="14" rx="3" fill="{c}" stroke="{t["border"]}"/>'
        for idx, c in enumerate(swatches)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="405" viewBox="0 0 840 405" role="img" aria-label="yash@systems-lab: Full-Stack and AI Systems Engineer, Web Dev Intern at Axlero, President at INVICTUS, Tech Lead at GDGoC VTU, 1st Place IBM Qiskit Fall Fest 2026.">
<rect x="0.5" y="0.5" width="839" height="404" rx="14" fill="{t['card']}" stroke="{t['border']}"/>
<path d="M0.5 40 H839.5" stroke="{t['border']}"/>
<text x="420.0" y="25" text-anchor="middle" font-family="{FONT_MONO}" font-size="12" fill="{t['muted']}">yash@systems-lab: ~ $ neofetch</text>
{ascii_svg}
<text x="316" y="86" font-family="{FONT_MONO}" font-size="15" font-weight="700"><tspan fill="{t['green']}">yash</tspan><tspan fill="{t['text']}">@</tspan><tspan fill="{t['blue']}">systems-lab</tspan></text>
<text x="316" y="104" font-family="{FONT_MONO}" font-size="14" fill="{t['subtle']}">──────────────────────────</text>
{specs_svg}
{swatch_svg}
</svg>"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "hero.svg").write_text(make_hero(), encoding="utf-8")

    builders = {
        "open-to-work": make_open_to_work,
        "achievements": make_achievements,
        "divider": make_divider,
        "systems-orb": make_systems_orb,
        "architecture": make_architecture,
        "neofetch": make_neofetch,
    }
    for name, fn in builders.items():
        for mode, theme in THEMES.items():
            (ASSETS / f"{name}-{mode}.svg").write_text(fn(theme), encoding="utf-8")

    print(f"Generated {1 + len(builders) * 2} SVG files in {ASSETS}")


if __name__ == "__main__":
    main()
