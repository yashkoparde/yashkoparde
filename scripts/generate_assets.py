"""Generate rich monochrome animated GIF assets for yashkoparde's GitHub profile."""

import math
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FONTS_DIR = Path(r"C:\Windows\Fonts")

FONT_BOLD = str(FONTS_DIR / "segoeuib.ttf")
FONT_REG = str(FONTS_DIR / "segoeui.ttf")
FONT_MONO = str(FONTS_DIR / "CascadiaMono.ttf")


def encode_gif(frames_dir: Path, out_path: Path, fps: int, max_colors: int = 96) -> None:
    """Encode PNG sequence to a crisp, palette-optimized animated GIF via FFmpeg."""
    palette = frames_dir / "palette.png"
    pattern = str(frames_dir / "frame_%04d.png")
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-framerate", str(fps), "-i", pattern,
            "-vf", f"palettegen=max_colors={max_colors}:stats_mode=diff",
            str(palette),
        ],
        check=True,
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-framerate", str(fps), "-i", pattern, "-i", str(palette),
            "-lavfi", "paletteuse=dither=bayer:bayer_scale=3",
            str(out_path),
        ],
        check=True,
    )


def icosahedron_geometry():
    """Return vertices and edges of a subdivided geodesic wireframe sphere."""
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    raw_verts = [
        (-1, phi, 0), (1, phi, 0), (-1, -phi, 0), (1, -phi, 0),
        (0, -1, phi), (0, 1, phi), (0, -1, -phi), (0, 1, -phi),
        (phi, 0, -1), (phi, 0, 1), (-phi, 0, -1), (-phi, 0, 1),
    ]
    verts = []
    for x, y, z in raw_verts:
        n = math.sqrt(x * x + y * y + z * z)
        verts.append((x / n, y / n, z / n))
    verts = np.array(verts, dtype=float)

    edges = set()
    for i in range(len(verts)):
        for j in range(i + 1, len(verts)):
            if np.linalg.norm(verts[i] - verts[j]) < 1.15:
                edges.add((i, j))

    adj = {i: set() for i in range(len(verts))}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    faces = []
    for i in range(len(verts)):
        for j in adj[i]:
            if j <= i:
                continue
            for k in adj[i].intersection(adj[j]):
                if k > j:
                    faces.append((i, j, k))

    sub_verts = list(verts)
    cache = {}

    def mid(a, b):
        key = (min(a, b), max(a, b))
        if key in cache:
            return cache[key]
        m = (sub_verts[a] + sub_verts[b]) / 2.0
        m = m / np.linalg.norm(m)
        idx = len(sub_verts)
        sub_verts.append(m)
        cache[key] = idx
        return idx

    sub_edges = set()
    for a, b, c in faces:
        ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
        for u, v in [(a, ab), (ab, b), (b, bc), (bc, c), (c, ca), (ca, a), (ab, bc), (bc, ca), (ca, ab)]:
            sub_edges.add((min(u, v), max(u, v)))

    return np.array(sub_verts, dtype=float), sorted(sub_edges)


def build_hero_gif(preview_out: Path | None = None) -> None:
    W, H = 1200, 350
    FPS = 25
    N_FRAMES = 90  # 3.6s seamless loop

    verts, edges = icosahedron_geometry()
    f_title = ImageFont.truetype(FONT_BOLD, 74)
    f_sub = ImageFont.truetype(FONT_REG, 23)
    f_mono = ImageFont.truetype(FONT_MONO, 14)
    f_badge = ImageFont.truetype(FONT_MONO, 13)

    # Pre-render 2x crisp background + subtle vignette + grid + typography
    SS = 2
    base = Image.new("RGB", (W * SS, H * SS), (9, 9, 11))
    d = ImageDraw.Draw(base)
    for gx in range(0, W * SS, 72):
        d.line([(gx, 0), (gx, H * SS)], fill=(20, 20, 24), width=1)
    for gy in range(0, H * SS, 72):
        d.line([(0, gy), (W * SS, gy)], fill=(20, 20, 24), width=1)

    # Soft radial glow behind right sphere
    cx2, cy2 = 1980, 350
    for r in range(440, 20, -18):
        v = int(9 + (1.0 - r / 440.0) ** 2 * 22)
        d.ellipse([cx2 - r, cy2 - r, cx2 + r, cy2 + r], fill=(v, v, v + 2))

    d.rounded_rectangle([1, 1, W * SS - 2, H * SS - 2], radius=28, outline=(42, 42, 46), width=2)
    m, tlen = 44, 24
    for cx, cy, sx, sy in [(m, m, 1, 1), (W * SS - m, m, -1, 1), (m, H * SS - m, 1, -1), (W * SS - m, H * SS - m, -1, -1)]:
        d.line([(cx, cy + sy * tlen), (cx, cy), (cx + sx * tlen, cy)], fill=(90, 90, 98), width=2)

    base = base.resize((W, H), Image.Resampling.LANCZOS)
    d = ImageDraw.Draw(base)

    d.rounded_rectangle([58, 48, 344, 78], radius=6, fill=(24, 24, 27), outline=(63, 63, 70), width=1)
    d.text((88, 55), "OPEN TO WORK · REMOTE READY", font=f_badge, fill=(228, 228, 231))
    d.text((56, 102), "Yash Koparde", font=f_title, fill=(252, 252, 253))
    d.text((58, 204), "Full-Stack  ·  AI Systems  ·  Quantum Computing  ·  Web3", font=f_sub, fill=(161, 161, 170))
    d.line([(58, 250), (740, 250)], fill=(39, 39, 42), width=1)
    meta_str = "Belagavi, India (IST)   ·   VTU CSE '28   ·   yashkoparde.vercel.app"
    d.text((58, 272), meta_str, font=f_mono, fill=(120, 120, 130))
    meta_cur_x = 58 + int(d.textlength(meta_str, font=f_mono)) + 10

    # Orbiting constellation particles
    rng = np.random.default_rng(42)
    n_pts = 26
    p_angles = rng.uniform(0, 2 * math.pi, n_pts)
    p_radii = rng.uniform(118, 178, n_pts)
    p_yoff = rng.uniform(-120, 120, n_pts)
    p_speed = rng.choice([-1, 1], n_pts)

    cx, cy = 990.0, 175.0
    radius = 114.0

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for i in range(N_FRAMES):
            frame = base.copy()
            draw = ImageDraw.Draw(frame)
            phase = i / N_FRAMES

            # Subtle diagonal light sweep across top border
            sweep_x = -200 + phase * (W + 400)
            for dx in range(-90, 91, 6):
                sx = int(sweep_x + dx)
                if 16 <= sx <= W - 16:
                    lum = int(42 + (1.0 - abs(dx) / 90.0) * 140)
                    draw.line([(sx, 0), (sx + 6, 0)], fill=(lum, lum, lum), width=2)

            # Blinking status dot & prompt cursor
            dot_b = int(110 + 145 * (0.5 + 0.5 * math.sin(phase * 4 * math.pi)))
            draw.ellipse([70, 58, 79, 67], fill=(dot_b, dot_b, dot_b))
            if (i // 11) % 2 == 0:
                draw.rectangle([meta_cur_x, 273, meta_cur_x + 9, 289], fill=(212, 212, 216))

            # Constellation halo nodes around sphere
            pts_xy = []
            for k in range(n_pts):
                ang = p_angles[k] + p_speed[k] * phase * 2 * math.pi
                px = cx + math.cos(ang) * p_radii[k]
                py = cy + math.sin(ang * 0.5) * 32 + p_yoff[k] * 0.65
                pts_xy.append((px, py))
            for a in range(n_pts):
                for b in range(a + 1, n_pts):
                    dist = math.hypot(pts_xy[a][0] - pts_xy[b][0], pts_xy[a][1] - pts_xy[b][1])
                    if dist < 85:
                        lum = int(28 + (1.0 - dist / 85.0) * 58)
                        draw.line([pts_xy[a], pts_xy[b]], fill=(lum, lum, lum), width=1)
            for px, py in pts_xy:
                draw.ellipse([px - 1.5, py - 1.5, px + 1.5, py + 1.5], fill=(110, 110, 120))

            # 3D wireframe sphere
            ay = phase * 2.0 * math.pi
            ax = 0.38 + 0.18 * math.sin(phase * 2.0 * math.pi)
            ry = np.array([[math.cos(ay), 0, math.sin(ay)], [0, 1, 0], [-math.sin(ay), 0, math.cos(ay)]])
            rx = np.array([[1, 0, 0], [0, math.cos(ax), -math.sin(ax)], [0, math.sin(ax), math.cos(ax)]])
            rot = verts @ ry.T @ rx.T

            projected = []
            for vx, vy, vz in rot:
                persp = 3.2 / (3.2 - vz)
                projected.append((cx + vx * radius * persp, cy + vy * radius * persp, vz))

            edge_depths = sorted(((0.5 * (projected[a][2] + projected[b][2]), a, b) for a, b in edges), key=lambda x: x[0])
            for z_mid, a, b in edge_depths:
                t = max(0.0, min(1.0, (z_mid + 1.0) * 0.5))
                lum = int(38 + (t ** 1.45) * 210)
                draw.line(
                    [(projected[a][0], projected[a][1]), (projected[b][0], projected[b][1])],
                    fill=(lum, lum, min(255, lum + 4)),
                    width=2 if t > 0.65 else 1,
                )
            for px, py, vz in projected:
                if vz > 0.25:
                    lum = int(130 + vz * 124)
                    draw.ellipse([px - 2.2, py - 2.2, px + 2.2, py + 2.2], fill=(lum, lum, lum))

            out_png = tmp_dir / f"frame_{i:04d}.png"
            frame.save(out_png)
            if i == 14 and preview_out is not None:
                frame.save(preview_out)

        encode_gif(tmp_dir, ASSETS / "hero.gif", FPS, max_colors=80)


def build_ticker_gif(preview_out: Path | None = None) -> None:
    """Render an animated typewriter headline bar GIF."""
    W, H = 1200, 50
    FPS = 20
    f_mono = ImageFont.truetype(FONT_MONO, 16)
    f_tag = ImageFont.truetype(FONT_MONO, 12)

    lines = [
        "1st Place @ IBM Qiskit Fall Fest 2026  —  QUANTA (500-course quantum scheduler)",
        "Winner @ VTU Internal Smart India Hackathon 2026  —  Group Leader",
        "Top 7 / 600 teams @ IIM Bangalore  —  Evidentia (Polygon + SHA-256)",
        "Top 100 / 11,000+ @ Faraway Japan Challenge  —  Parakh AI Assessment",
        "Web Dev Intern @ Axlero  —  500+ active users  ·  -20% load time",
    ]

    base = Image.new("RGB", (W, H), (14, 14, 17))
    d = ImageDraw.Draw(base)
    d.rounded_rectangle([0, 0, W - 1, H - 1], radius=8, fill=(14, 14, 17), outline=(39, 39, 42), width=1)
    d.rounded_rectangle([14, 11, 86, 39], radius=4, fill=(28, 28, 32), outline=(63, 63, 70), width=1)
    d.text((25, 18), "LIVE LOG", font=f_tag, fill=(212, 212, 216))

    timeline = []
    for idx, text in enumerate(lines):
        # Type in 2 chars per frame for snappy typing
        for c in range(2, len(text) + 2, 2):
            timeline.append((text[:c], True))
        for k in range(26):
            timeline.append((text, (k // 5) % 2 == 0))
        # Quick erase
        for c in range(len(text), 0, -5):
            timeline.append((text[:c], True))

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for i, (txt, show_cur) in enumerate(timeline):
            frame = base.copy()
            draw = ImageDraw.Draw(frame)
            draw.text((104, 15), txt, font=f_mono, fill=(244, 244, 245))
            if show_cur:
                cx = 104 + int(draw.textlength(txt, font=f_mono)) + 4
                draw.rectangle([cx, 15, cx + 9, 34], fill=(244, 244, 245))
            frame.save(tmp_dir / f"frame_{i:04d}.png")
            if i == 50 and preview_out is not None:
                frame.save(preview_out)
        encode_gif(tmp_dir, ASSETS / "ticker.gif", FPS, max_colors=32)


def build_highlights_gif(preview_out: Path | None = None) -> None:
    """Render an animated 4-card KPI showcase with traveling shimmer border."""
    W, H = 1200, 140
    FPS = 25
    N_FRAMES = 80

    f_num = ImageFont.truetype(FONT_MONO, 11.5)
    f_big = ImageFont.truetype(FONT_BOLD, 30)
    f_sub = ImageFont.truetype(FONT_REG, 14)
    f_foot = ImageFont.truetype(FONT_MONO, 11.5)

    cards = [
        ("01 // QUANTUM", "1ST PLACE", "IBM Qiskit Fall Fest '26", "QUANTA · up to 500 courses"),
        ("02 // NATIONAL", "SIH '26 WINNER", "VTU Internal Round", "Group Leader · SIH '25 Qual."),
        ("03 // WEB3 & AI", "TOP 7 / 600", "IIM Bangalore Hackathon", "Evidentia · Top 100 Faraway"),
        ("04 // PRODUCTION", "500+ USERS", "Axlero Innovative Sol.", "-20% load · 8-dev team lead"),
    ]
    cw, gap = 285, 20

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for i in range(N_FRAMES):
            phase = i / N_FRAMES
            active_idx = int(phase * 4) % 4
            local_p = (phase * 4) % 1.0

            frame = Image.new("RGB", (W, H), (9, 9, 11))
            draw = ImageDraw.Draw(frame)

            for ci, (tag, big, sub, foot) in enumerate(cards):
                x = ci * (cw + gap)
                is_act = ci == active_idx
                # Smooth brightness pulse for active card border
                pulse = 0.5 * (1.0 - math.cos(local_p * 2 * math.pi)) if is_act else 0.0
                bd = int(42 + pulse * 145)
                bg = int(14 + pulse * 8)

                draw.rounded_rectangle([x, 0, x + cw - 1, H - 1], radius=10, fill=(bg, bg, bg + 3), outline=(bd, bd, bd + 4), width=1)
                # Top accent bar on active card
                if is_act:
                    bar_w = int(cw * (0.25 + 0.65 * pulse))
                    draw.rectangle([x + 16, 0, x + 16 + bar_w, 2], fill=(235, 235, 240))

                dot_lum = int(110 + pulse * 145)
                draw.ellipse([x + cw - 24, 18, x + cw - 17, 25], fill=(dot_lum, dot_lum, dot_lum))
                draw.text((x + 20, 16), tag, font=f_num, fill=(130, 130, 140))
                draw.text((x + 20, 42), big, font=f_big, fill=(250, 250, 252))
                draw.text((x + 20, 84), sub, font=f_sub, fill=(180, 180, 190))
                draw.text((x + 20, 108), foot, font=f_foot, fill=(113, 113, 122))

            frame.save(tmp_dir / f"frame_{i:04d}.png")
            if i == 10 and preview_out is not None:
                frame.save(preview_out)

        encode_gif(tmp_dir, ASSETS / "highlights.gif", FPS, max_colors=64)


def build_terminal_gif(preview_out: Path | None = None) -> None:
    W, H = 600, 380
    FPS = 14

    f_hdr = ImageFont.truetype(FONT_MONO, 12.5)
    f_term = ImageFont.truetype(FONT_MONO, 13.5)

    base = Image.new("RGB", (W, H), (9, 9, 11))
    d = ImageDraw.Draw(base)
    d.rounded_rectangle([0, 0, W - 1, H - 1], radius=12, fill=(9, 9, 11), outline=(42, 42, 46), width=1)
    d.rounded_rectangle([1, 1, W - 2, 38], radius=11, fill=(24, 24, 27))
    d.rectangle([1, 20, W - 2, 38], fill=(24, 24, 27))
    d.line([(1, 38), (W - 2, 38)], fill=(42, 42, 46), width=1)
    for idx, shade in enumerate([(92, 92, 100), (68, 68, 76), (48, 48, 54)]):
        bx = 18 + idx * 18
        d.ellipse([bx, 14, bx + 10, 24], fill=shade)
    d.text((228, 12), "yash@belagavi ~ zsh", font=f_hdr, fill=(161, 161, 170))

    script = [
        ("cmd", "$ whoami"),
        ("out", "Yash Koparde  ·  B.E. CSE '28 @ VTU (8.4/10)"),
        ("cmd", "$ cat work.log"),
        ("out", "Axlero Solutions    | Intern (500+ users, -20% load)"),
        ("out", "Berlin Remote Team  | Led 8 devs, shipped 5+ web apps"),
        ("out", "INVICTUS & GDGoC    | Club President & Tech Lead (+40%)"),
        ("cmd", "$ ls -1 featured/"),
        ("out", "quanta/  evidentia/  parakh/  sampark/  wheyo/"),
        ("cmd", "$ cat awards.txt"),
        ("out", "1st Place  IBM Qiskit Fall Fest '26  (QUANTA)"),
        ("out", "1st Place  VTU Internal SIH 2026     (Group Leader)"),
        ("out", "Top 7/600  IIM Bangalore             (Evidentia)"),
        ("out", "Top 100    Faraway Japan · 11K+      (Parakh)"),
        ("cmd", "$ ./status --open-to-work"),
        ("out", "ready: Full-Stack, Backend & Applied AI roles."),
    ]

    timeline = []
    shown = []
    for kind, text in script:
        if kind == "cmd":
            for c in range(2, len(text) + 2, 2):
                cur = shown + [("cmd", text[:c])]
                timeline.append((cur, len(cur) - 1, len(text[:c])))
            for _ in range(3):
                timeline.append((shown + [("cmd", text)], len(shown), len(text)))
            shown = shown + [("cmd", text)]
        else:
            shown = shown + [("out", text)]
            timeline.append((list(shown), -1, 0))

    for _ in range(32):
        timeline.append((list(shown) + [("cmd", "$ ")], len(shown), 2))

    char_w = 8.12
    line_h = 20

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for i, (lines, cur_idx, cur_chars) in enumerate(timeline):
            frame = base.copy()
            draw = ImageDraw.Draw(frame)
            y0 = 52
            for li, (kind, txt) in enumerate(lines):
                y = y0 + li * line_h
                if kind == "cmd":
                    draw.text((22, y), txt[:2], font=f_term, fill=(113, 113, 122))
                    draw.text((22 + int(2 * char_w), y), txt[2:], font=f_term, fill=(250, 250, 250))
                else:
                    draw.text((22, y), txt, font=f_term, fill=(168, 168, 178))

                if li == cur_idx and (i % 6 < 4):
                    cx = 22 + int(cur_chars * char_w) + 2
                    draw.rectangle([cx, y + 1, cx + 8, y + 15], fill=(244, 244, 245))

            out_png = tmp_dir / f"frame_{i:04d}.png"
            frame.save(out_png)
            if i == len(timeline) - 1 and preview_out is not None:
                frame.save(preview_out)

        encode_gif(tmp_dir, ASSETS / "terminal.gif", FPS, max_colors=48)


def build_architecture_gif(preview_out: Path | None = None) -> None:
    """Render an animated system pipeline GIF with streaming monochrome data packets."""
    W, H = 1200, 260
    FPS = 25
    N_FRAMES = 75

    f_hdr = ImageFont.truetype(FONT_MONO, 12)
    f_title = ImageFont.truetype(FONT_BOLD, 19)
    f_mono = ImageFont.truetype(FONT_MONO, 12)
    f_small = ImageFont.truetype(FONT_REG, 13)

    base = Image.new("RGB", (W, H), (9, 9, 11))
    d = ImageDraw.Draw(base)
    d.rounded_rectangle([0, 0, W - 1, H - 1], radius=12, fill=(9, 9, 11), outline=(42, 42, 46), width=1)
    d.text((28, 22), "END-TO-END SYSTEMS PIPELINE  ·  LIVE DATAFLOW", font=f_hdr, fill=(120, 120, 130))

    # Boxes
    boxes = [
        (28, 60, 218, 118, "01 · INTERFACE", "Client UI", "Next.js · React · TS"),
        (280, 60, 228, 118, "02 · TRANSPORT", "API & Real-Time", "Node · FastAPI · WS"),
        (946, 60, 226, 118, "04 · PERSISTENCE", "Data & Cloud", "Postgres · Supabase · AWS"),
    ]
    for x, y, w, h, tag, title, sub in boxes:
        d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=(17, 17, 20), outline=(52, 52, 58), width=1)
        d.text((x + 16, y + 16), tag, font=f_hdr, fill=(113, 113, 122))
        d.text((x + 16, y + 42), title, font=f_title, fill=(250, 250, 250))
        d.text((x + 16, y + 78), sub, font=f_mono, fill=(161, 161, 170))

    # Engines container
    d.rounded_rectangle([542, 50, 912, 188], radius=10, fill=(14, 14, 17), outline=(63, 63, 70), width=1)
    d.text((560, 62), "03 · COMPUTE & VERIFICATION ENGINES", font=f_hdr, fill=(161, 161, 170))
    engines = [
        (560, 90, 108, 82, "AI / ML", "TF · MediaPipe"),
        (676, 90, 108, 82, "QUANTUM", "Qiskit · QAOA"),
        (792, 90, 106, 82, "WEB3", "Polygon · Web3"),
    ]
    for x, y, w, h, title, sub in engines:
        d.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=(9, 9, 11), outline=(52, 52, 58), width=1)
        tw = d.textlength(title, font=f_mono)
        sw = d.textlength(sub, font=f_small)
        d.text((x + (w - tw) / 2, y + 20), title, font=f_mono, fill=(244, 244, 245))
        d.text((x + (w - sw) / 2, y + 46), sub, font=f_small, fill=(140, 140, 150))

    # Bottom status line
    d.line([(28, 210), (1172, 210)], fill=(36, 36, 40), width=1)
    d.text((28, 224), "PRODUCTION TELEMETRY:  500+ active users @ Axlero  ·  -20% load time  ·  500-course QAOA  ·  zero-PII Polygon proofs", font=f_mono, fill=(120, 120, 130))

    # Bus segments for animated light packets
    segments = [
        (246, 119, 280, 119),
        (508, 119, 542, 119),
        (912, 119, 946, 119),
    ]

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for i in range(N_FRAMES):
            phase = i / N_FRAMES
            frame = base.copy()
            draw = ImageDraw.Draw(frame)

            for sx, sy, ex, ey in segments:
                draw.line([(sx, sy), (ex, ey)], fill=(70, 70, 78), width=2)
                px = sx + ((phase * 2.0) % 1.0) * (ex - sx)
                draw.ellipse([px - 4, sy - 4, px + 4, sy + 4], fill=(250, 250, 250))

            # Traveling pulse across top horizontal bus
            bus_x = 120 + phase * 960
            for dx in range(-40, 41, 4):
                x = int(bus_x + dx)
                if 28 <= x <= 1172:
                    lum = int(36 + (1.0 - abs(dx) / 40.0) * 180)
                    draw.line([(x, 210), (x + 4, 210)], fill=(lum, lum, lum), width=2)

            # Active glow rotating across the 3 engine boxes
            act = int(phase * 3) % 3
            ex, ey, ew, eh, _, _ = engines[act]
            draw.rounded_rectangle([ex, ey, ex + ew, ey + eh], radius=8, outline=(220, 220, 228), width=1)

            frame.save(tmp_dir / f"frame_{i:04d}.png")
            if i == 15 and preview_out is not None:
                frame.save(preview_out)

        encode_gif(tmp_dir, ASSETS / "architecture.gif", FPS, max_colors=64)


def build_wave_gif(preview_out: Path | None = None) -> None:
    """Render a 3D perspective monochrome dot-matrix ocean wave ribbon."""
    W, H = 1200, 124
    FPS = 25
    N_FRAMES = 75

    nx, nz = 60, 12
    xs = np.linspace(-1.45, 1.45, nx)
    zs = np.linspace(0.6, 2.8, nz)
    X, Z = np.meshgrid(xs, zs)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for i in range(N_FRAMES):
            phase = (i / N_FRAMES) * 2.0 * math.pi
            frame = Image.new("RGB", (W, H), (9, 9, 11))
            draw = ImageDraw.Draw(frame)
            draw.rounded_rectangle([0, 0, W - 1, H - 1], radius=12, outline=(39, 39, 42), width=1)

            Y = 0.22 * np.sin(X * 3.1 - phase) + 0.14 * np.cos(Z * 2.6 + phase)
            for zi in range(nz - 1, -1, -1):
                z_val = Z[zi, 0]
                depth_t = 1.0 - (z_val - 0.6) / 2.2
                lum = int(42 + (depth_t ** 1.3) * 200)
                r = 2.4 if depth_t > 0.65 else 1.6
                for xi in range(nx):
                    px = W * 0.5 + (X[zi, xi] / z_val) * 680.0
                    py = 44.0 + ((0.38 - Y[zi, xi]) / z_val) * 115.0
                    if 16 <= px <= W - 16 and 10 <= py <= H - 10:
                        draw.ellipse([px - r, py - r, px + r, py + r], fill=(lum, lum, min(255, lum + 3)))

            frame.save(tmp_dir / f"frame_{i:04d}.png")
            if i == 0 and preview_out is not None:
                frame.save(preview_out)

        encode_gif(tmp_dir, ASSETS / "wave.gif", FPS, max_colors=48)


def build_footer_gif(preview_out: Path | None = None) -> None:
    """Render an animated layered monochrome sine-wave footer."""
    W, H = 1200, 96
    FPS = 25
    N_FRAMES = 75
    f_mono = ImageFont.truetype(FONT_MONO, 13)
    xs = np.linspace(0, 2 * math.pi * 2.0, W)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for i in range(N_FRAMES):
            phase = (i / N_FRAMES) * 2.0 * math.pi
            frame = Image.new("RGB", (W, H), (9, 9, 11))
            draw = ImageDraw.Draw(frame)
            draw.rounded_rectangle([0, 0, W - 1, H - 1], radius=12, outline=(39, 39, 42), width=1)

            layers = [
                (1.0, 12.0, 56.0, (36, 36, 40)),
                (-1.5, 9.0, 62.0, (64, 64, 72)),
                (2.0, 6.0, 68.0, (125, 125, 135)),
            ]
            for mult, amp, yoff, col in layers:
                ys = yoff + amp * np.sin(xs * abs(mult) + (phase if mult > 0 else -phase))
                pts = list(zip(range(W), ys.astype(int).tolist()))
                draw.line(pts, fill=col, width=1)

            footer_txt = "BELAGAVI · REMOTE-READY · LET'S BUILD"
            fw = draw.textlength(footer_txt, font=f_mono)
            draw.text(((W - fw) / 2, 22), footer_txt, font=f_mono, fill=(212, 212, 216))
            frame.save(tmp_dir / f"frame_{i:04d}.png")
            if i == 10 and preview_out is not None:
                frame.save(preview_out)

        encode_gif(tmp_dir, ASSETS / "footer.gif", FPS, max_colors=48)


def build_divider_gif() -> None:
    W, H = 1200, 10
    FPS = 25
    N_FRAMES = 60

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        xs = np.arange(W, dtype=float)
        for i in range(N_FRAMES):
            center = -120.0 + (i / N_FRAMES) * (W + 240.0)
            dist = np.abs(xs - center)
            glow = np.exp(-((dist / 85.0) ** 2))
            line_lum = (36 + glow * 200).astype(np.uint8)

            arr = np.zeros((H, W, 3), dtype=np.uint8)
            arr[:, :, :] = 12
            arr[4:6, :, 0] = line_lum
            arr[4:6, :, 1] = line_lum
            arr[4:6, :, 2] = line_lum
            Image.fromarray(arr, mode="RGB").save(tmp_dir / f"frame_{i:04d}.png")

        encode_gif(tmp_dir, ASSETS / "divider.gif", FPS, max_colors=32)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for old in ASSETS.glob("*"):
        if old.is_file():
            old.unlink()

    scratch = Path(r"C:\Users\yashk\.gemini\antigravity\brain\cc30d48b-9834-48ac-b73e-ac42977ffb06\scratch")
    scratch.mkdir(parents=True, exist_ok=True)

    build_hero_gif(scratch / "hero_preview.png")
    build_ticker_gif(scratch / "ticker_preview.png")
    build_highlights_gif(scratch / "highlights_preview.png")
    build_terminal_gif(scratch / "terminal_preview.png")
    build_architecture_gif(scratch / "architecture_preview.png")
    build_wave_gif(scratch / "wave_preview.png")
    build_footer_gif(scratch / "footer_preview.png")
    build_divider_gif()

    for f in sorted(ASSETS.glob("*.gif")):
        print(f"{f.name}: {f.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
