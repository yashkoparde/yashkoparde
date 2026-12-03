"""Generate monochrome architectural dark and light SVG assets for yashkoparde's profile README."""

from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "dark": {
        "bg": "#09090b",
        "surface": "#111114",
        "surface_alt": "#18181b",
        "border": "#27272a",
        "border_strong": "#3f3f46",
        "text": "#fafafa",
        "text_sec": "#a1a1aa",
        "text_dim": "#71717a",
        "accent": "#e4e4e7",
        "grid": "#ffffff",
        "grid_op": "0.04",
        "beam": "#ffffff",
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#fafafa",
        "surface_alt": "#f4f4f5",
        "border": "#e4e4e7",
        "border_strong": "#d4d4d8",
        "text": "#09090b",
        "text_sec": "#52525b",
        "text_dim": "#71717a",
        "accent": "#18181b",
        "grid": "#000000",
        "grid_op": "0.045",
        "beam": "#09090b",
    },
}

FONT_SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Arial,sans-serif"
FONT_MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"


def make_hero(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="276" viewBox="0 0 1200 276" role="img" aria-label="Yash Koparde. Full-Stack, AI Systems, Quantum and Web3 Engineer.">
<style>
.pulse{{animation:p 2s ease-in-out infinite}}
@keyframes p{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
.spin{{transform-origin:1030px 138px;animation:r 28s linear infinite}}
.spin2{{transform-origin:1030px 138px;animation:r2 18s linear infinite}}
@keyframes r{{to{{transform:rotate(360deg)}}}}
@keyframes r2{{to{{transform:rotate(-360deg)}}}}
.scan{{animation:s 6s linear infinite}}
@keyframes s{{0%{{transform:translateX(-260px)}}100%{{transform:translateX(1200px)}}}}
@media (prefers-reduced-motion:reduce){{.pulse,.spin,.spin2,.scan{{animation:none}}}}
</style>
<defs>
<pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse">
  <path d="M36 0H0V36" fill="none" stroke="{t['grid']}" stroke-opacity="{t['grid_op']}"/>
</pattern>
<linearGradient id="beam" x1="0" x2="1">
  <stop offset="0" stop-color="{t['beam']}" stop-opacity="0"/>
  <stop offset=".5" stop-color="{t['beam']}" stop-opacity="0.045"/>
  <stop offset="1" stop-color="{t['beam']}" stop-opacity="0"/>
</linearGradient>
<clipPath id="clip"><rect width="1200" height="276" rx="14"/></clipPath>
</defs>
<g clip-path="url(#clip)">
  <rect width="1200" height="276" fill="{t['bg']}"/>
  <rect width="1200" height="276" fill="url(#grid)"/>
  <rect class="scan" y="0" width="260" height="276" fill="url(#beam)"/>
  <!-- Architectural wireframe rings on right -->
  <g opacity="0.55">
    <circle cx="1030" cy="138" r="88" fill="none" stroke="{t['border_strong']}" stroke-width="1"/>
    <circle class="spin" cx="1030" cy="138" r="70" fill="none" stroke="{t['text_dim']}" stroke-width="1" stroke-dasharray="6 8"/>
    <circle class="spin2" cx="1030" cy="138" r="46" fill="none" stroke="{t['text_sec']}" stroke-width="1" stroke-dasharray="3 6"/>
    <circle cx="1030" cy="138" r="18" fill="none" stroke="{t['accent']}" stroke-width="1.2"/>
    <line x1="922" y1="138" x2="1138" y2="138" stroke="{t['border']}" stroke-width="1"/>
    <line x1="1030" y1="30" x2="1030" y2="246" stroke="{t['border']}" stroke-width="1"/>
    <circle cx="1030" cy="138" r="3.5" fill="{t['text']}"/>
  </g>
</g>
<rect x="0.5" y="0.5" width="1199" height="275" rx="14" fill="none" stroke="{t['border']}"/>
<!-- Corner registration marks -->
<path d="M22 34V22H34 M1166 22H1178V34 M22 242V254H34 M1166 254H1178V242" fill="none" stroke="{t['border_strong']}" stroke-width="1.5"/>

<rect x="56" y="42" width="214" height="28" rx="4" fill="{t['surface_alt']}" stroke="{t['border_strong']}"/>
<circle class="pulse" cx="73" cy="56" r="4" fill="{t['text']}"/>
<text x="86" y="60" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{t['text']}" letter-spacing="1.4">OPEN TO WORK · REMOTE</text>

<text x="56" y="138" font-family="{FONT_SANS}" font-size="64" font-weight="800" fill="{t['text']}" letter-spacing="-1.8">Yash Koparde</text>
<text x="58" y="178" font-family="{FONT_SANS}" font-size="21" font-weight="400" fill="{t['text_sec']}">Full-Stack &amp; AI Systems Engineer  /  Quantum Computing  /  Web3</text>

<line x1="56" y1="210" x2="860" y2="210" stroke="{t['border']}"/>
<text x="56" y="236" font-family="{FONT_MONO}" font-size="12.5" fill="{t['text_dim']}">BELAGAVI, INDIA (IST)   ·   VTU CSE &apos;28   ·   YASHKOPARDE.VERCEL.APP   ·   YASHKOPARDE2022@GMAIL.COM</text>
</svg>"""


def make_dossier(t: dict) -> str:
    rows = [
        ("ROLE", "Full-Stack &amp; AI Systems"),
        ("WORK", "Axlero Solutions (500+ users)"),
        ("LEAD", "INVICTUS Pres. · GDGoC Tech Lead"),
        ("EDU", "B.E. CSE @ VTU · CGPA 8.4/10"),
        ("STACK", "TS · Python · C++ · Next.js · Node"),
        ("DATA", "PostgreSQL · Supabase · MongoDB"),
        ("AI / Q", "TensorFlow · MediaPipe · Qiskit"),
        ("WEB3", "Polygon · Smart Contracts · SHA256"),
        ("INFRA", "Docker · Actions · AWS · GCP"),
        ("CERT", "DGCA Certified Drone Pilot"),
    ]
    rows_svg = []
    y = 84
    for k, v in rows:
        rows_svg.append(
            f'<text x="24" y="{y}" font-family="{FONT_MONO}" font-size="11.5" fill="{t["text_dim"]}" letter-spacing="0.8">{k}</text>'
            f'<text x="128" y="{y}" font-family="{FONT_MONO}" font-size="12" fill="{t["text"]}">{v}</text>'
            f'<line x1="24" y1="{y + 10}" x2="516" y2="{y + 10}" stroke="{t["border"]}" stroke-opacity="0.6"/>'
        )
        y += 28
    rows_str = "".join(rows_svg)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="540" height="390" viewBox="0 0 540 390" role="img" aria-label="Engineering dossier for Yash Koparde">
<rect x="0.5" y="0.5" width="539" height="389" rx="12" fill="{t['surface']}" stroke="{t['border']}"/>
<rect x="0.5" y="0.5" width="539" height="40" rx="12" fill="{t['surface_alt']}"/>
<rect x="0.5" y="28" width="539" height="12" fill="{t['surface_alt']}"/>
<line x1="0.5" y1="40.5" x2="539.5" y2="40.5" stroke="{t['border']}"/>
<text x="24" y="25" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t['text']}" letter-spacing="1.2">SPEC // YASH.KOPARDE</text>
<text x="516" y="25" text-anchor="end" font-family="{FONT_MONO}" font-size="11" fill="{t['text_dim']}">v2026.12</text>
{rows_str}
<text x="24" y="370" font-family="{FONT_MONO}" font-size="11" fill="{t['text_dim']}">STATUS: SHIPPING FULL-STACK, AI &amp; QUANTUM SYSTEMS</text>
</svg>"""


def make_metrics(t: dict) -> str:
    items = [
        ("01", "1ST PLACE", "IBM Qiskit Fall Fest '26", "QUANTA (up to 500 courses)"),
        ("02", "WINNER", "VTU Internal SIH 2026", "Group Leader · SIH '25 Qual."),
        ("03", "TOP 7 / 600", "IIM Bangalore Hackathon", "Evidentia · Top 100/11K+ Faraway"),
        ("04", "500+ USERS", "Axlero Production Apps", "-20% load · 8-dev team lead"),
    ]
    cards = []
    w = 285
    gap = 20
    for i, (num, big, title, sub) in enumerate(items):
        x = i * (w + gap)
        cards.append(
            f'<rect x="{x + 0.5}" y="0.5" width="{w - 1}" height="119" rx="10" fill="{t["surface"]}" stroke="{t["border"]}"/>'
            f'<text x="{x + 20}" y="28" font-family="{FONT_MONO}" font-size="11" fill="{t["text_dim"]}">{num} //</text>'
            f'<text x="{x + 20}" y="62" font-family="{FONT_SANS}" font-size="26" font-weight="800" fill="{t["text"]}" letter-spacing="-0.5">{big}</text>'
            f'<text x="{x + 20}" y="86" font-family="{FONT_SANS}" font-size="12.5" font-weight="600" fill="{t["text_sec"]}">{title}</text>'
            f'<text x="{x + 20}" y="104" font-family="{FONT_MONO}" font-size="10.5" fill="{t["text_dim"]}">{sub}</text>'
        )
    cards_str = "".join(cards)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="120" viewBox="0 0 1200 120" role="img" aria-label="Key achievements: 1st Place IBM Qiskit Fall Fest 2026, VTU SIH 2026 Winner, Top 7 of 600 at IIM Bangalore, 500+ users in production.">
{cards_str}
</svg>"""


def make_blueprint(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="250" viewBox="0 0 1200 250" role="img" aria-label="Systems blueprint: Client UI to API Gateway to Compute Engines (AI/ML, Quantum QAOA, Polygon Web3) to Data and CI/CD.">
<style>
.flow{{stroke-dasharray:5 6;animation:dash 1.2s linear infinite}}
@keyframes dash{{to{{stroke-dashoffset:-22}}}}
@media (prefers-reduced-motion:reduce){{.flow{{animation:none}}}}
</style>
<defs>
<marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
  <path d="M0,0 L10,5 L0,10 z" fill="{t['text_sec']}"/>
</marker>
</defs>
<rect x="0.5" y="0.5" width="1199" height="249" rx="12" fill="{t['bg']}" stroke="{t['border']}"/>
<text x="28" y="32" font-family="{FONT_MONO}" font-size="11.5" fill="{t['text_dim']}" letter-spacing="1.2">SYSTEM ARCHITECTURE BLUEPRINT  //  MONOCHROME PIPELINE</text>

<!-- Stage 1 -->
<rect x="28" y="64" width="210" height="114" rx="10" fill="{t['surface']}" stroke="{t['border']}"/>
<text x="46" y="90" font-family="{FONT_MONO}" font-size="10.5" fill="{t['text_dim']}">01 · INTERFACE</text>
<text x="46" y="118" font-family="{FONT_SANS}" font-size="18" font-weight="700" fill="{t['text']}">Client Layer</text>
<text x="46" y="142" font-family="{FONT_MONO}" font-size="11.5" fill="{t['text_sec']}">Next.js · React · TS</text>
<text x="46" y="160" font-family="{FONT_MONO}" font-size="11.5" fill="{t['text_dim']}">Dashboards · SSR · UX</text>

<!-- Stage 2 -->
<rect x="282" y="64" width="220" height="114" rx="10" fill="{t['surface']}" stroke="{t['border_strong']}"/>
<text x="300" y="90" font-family="{FONT_MONO}" font-size="10.5" fill="{t['text_dim']}">02 · TRANSPORT</text>
<text x="300" y="118" font-family="{FONT_SANS}" font-size="18" font-weight="700" fill="{t['text']}">API &amp; Real-Time</text>
<text x="300" y="142" font-family="{FONT_MONO}" font-size="11.5" fill="{t['text_sec']}">Node · Express · FastAPI</text>
<text x="300" y="160" font-family="{FONT_MONO}" font-size="11.5" fill="{t['text_dim']}">REST · WebSockets · Auth</text>

<!-- Stage 3 -->
<rect x="546" y="54" width="376" height="134" rx="10" fill="{t['surface_alt']}" stroke="{t['border_strong']}" stroke-dasharray="4 4"/>
<text x="564" y="78" font-family="{FONT_MONO}" font-size="10.5" fill="{t['text_dim']}">03 · DOMAIN ENGINES</text>
<rect x="564" y="92" width="106" height="78" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
<text x="617" y="124" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['text']}">AI / ML</text>
<text x="617" y="144" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{t['text_sec']}">TF · MediaPipe</text>

<rect x="681" y="92" width="106" height="78" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
<text x="734" y="124" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['text']}">QUANTUM</text>
<text x="734" y="144" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{t['text_sec']}">Qiskit · QAOA</text>

<rect x="798" y="92" width="106" height="78" rx="8" fill="{t['bg']}" stroke="{t['border']}"/>
<text x="851" y="124" text-anchor="middle" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['text']}">WEB3</text>
<text x="851" y="144" text-anchor="middle" font-family="{FONT_SANS}" font-size="10.5" fill="{t['text_sec']}">Polygon · SHA256</text>

<!-- Stage 4 -->
<rect x="966" y="64" width="206" height="114" rx="10" fill="{t['surface']}" stroke="{t['border']}"/>
<text x="984" y="90" font-family="{FONT_MONO}" font-size="10.5" fill="{t['text_dim']}">04 · PERSISTENCE</text>
<text x="984" y="118" font-family="{FONT_SANS}" font-size="18" font-weight="700" fill="{t['text']}">Data &amp; Cloud</text>
<text x="984" y="142" font-family="{FONT_MONO}" font-size="11.5" fill="{t['text_sec']}">Postgres · Supabase</text>
<text x="984" y="160" font-family="{FONT_MONO}" font-size="11.5" fill="{t['text_dim']}">Docker · Vercel · AWS</text>

<!-- Flow arrows -->
<line class="flow" x1="238" y1="121" x2="280" y2="121" stroke="{t['text_sec']}" stroke-width="1.5" marker-end="url(#ah)"/>
<line class="flow" x1="502" y1="121" x2="544" y2="121" stroke="{t['text_sec']}" stroke-width="1.5" marker-end="url(#ah)"/>
<line class="flow" x1="922" y1="121" x2="964" y2="121" stroke="{t['text_sec']}" stroke-width="1.5" marker-end="url(#ah)"/>

<line x1="28" y1="208" x2="1172" y2="208" stroke="{t['border']}"/>
<text x="28" y="230" font-family="{FONT_MONO}" font-size="11" fill="{t['text_dim']}">VERIFIED IN PRODUCTION: 500+ ACTIVE USERS  ·  -20% LOAD TIME  ·  500-COURSE CLASH-FREE QAOA SCHEDULER  ·  OFF-CHAIN PII + ON-CHAIN HASHING</text>
</svg>"""


def make_rule(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="16" viewBox="0 0 1200 16" role="img" aria-label="">
<style>
.glint{{animation:g 4.5s ease-in-out infinite}}
@keyframes g{{0%{{transform:translateX(-180px)}}100%{{transform:translateX(1200px)}}}}
@media (prefers-reduced-motion:reduce){{.glint{{animation:none}}}}
</style>
<defs>
<linearGradient id="pulse" x1="0" x2="1">
  <stop offset="0" stop-color="{t['accent']}" stop-opacity="0"/>
  <stop offset=".5" stop-color="{t['accent']}" stop-opacity="0.85"/>
  <stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/>
</linearGradient>
<clipPath id="rclip"><rect x="0" y="7" width="1200" height="2"/></clipPath>
</defs>
<line x1="0" y1="8" x2="1200" y2="8" stroke="{t['border']}" stroke-width="1"/>
<g clip-path="url(#rclip)">
  <rect class="glint" x="0" y="6" width="180" height="4" fill="url(#pulse)"/>
</g>
</svg>"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for old in ASSETS.glob("*.svg"):
        old.unlink()

    builders = {
        "hero": make_hero,
        "dossier": make_dossier,
        "metrics": make_metrics,
        "blueprint": make_blueprint,
        "rule": make_rule,
    }
    for name, fn in builders.items():
        for mode, theme in THEMES.items():
            (ASSETS / f"{name}-{mode}.svg").write_text(fn(theme), encoding="utf-8")

    print(f"Generated {len(builders) * 2} monochrome SVGs in {ASSETS}")


if __name__ == "__main__":
    main()
