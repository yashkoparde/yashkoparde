"""Generate crisp monochrome animated GIF assets using Pillow, NumPy, and FFmpeg."""

import math
import shutil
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


def encode_gif(frames_dir: Path, out_path: Path, fps: int) -> None:
    """Encode PNG sequence to a crisp, palette-optimized animated GIF via FFmpeg."""
    palette = frames_dir / "palette.png"
    pattern = str(frames_dir / "frame_%04d.png")
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-framerate", str(fps), "-i", pattern,
            "-vf", "palettegen=max_colors=128:stats_mode=diff",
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
    """Return vertices and edges of a subdivided geodesic/icosahedron wireframe."""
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
            d = np.linalg.norm(verts[i] - verts[j])
            if d < 1.15:
                edges.add((i, j))

    # Add inner dual-like connecting rings by subdividing midpoints on faces
    faces = []
    edge_list = list(edges)
    adj = {i: set() for i in range(len(verts))}
    for a, b in edge_list:
        adj[a].add(b)
        adj[b].add(a)
    for i in range(len(verts)):
        for j in adj[i]:
            if j <= i:
                continue
            for k in adj[i].intersection(adj[j]):
                if k > j:
                    faces.append((i, j, k))

    sub_verts = list(verts)
    midpoint_cache = {}

    def get_mid(a, b):
        key = (min(a, b), max(a, b))
        if key in midpoint_cache:
            return midpoint_cache[key]
        m = (sub_verts[a] + sub_verts[b]) / 2.0
        m = m / np.linalg.norm(m)
        idx = len(sub_verts)
        sub_verts.append(m)
        midpoint_cache[key] = idx
        return idx

    sub_edges = set()
    for a, b, c in faces:
        ab = get_mid(a, b)
        bc = get_mid(b, c)
        ca = get_mid(c, a)
        for u, v in [(a, ab), (ab, b), (b, bc), (bc, c), (c, ca), (ca, a), (ab, bc), (bc, ca), (ca, ab)]:
            sub_edges.add((min(u, v), max(u, v)))

    return np.array(sub_verts, dtype=float), sorted(sub_edges)


def build_hero_gif(preview_out: Path | None = None) -> None:
    W, H = 1200, 300
    FPS = 25
    N_FRAMES = 100  # 4.0s exact 360-deg rotation loop

    verts, edges = icosahedron_geometry()
    f_title = ImageFont.truetype(FONT_BOLD, 66)
    f_sub = ImageFont.truetype(FONT_REG, 22)
    f_mono = ImageFont.truetype(FONT_MONO, 14)
    f_badge = ImageFont.truetype(FONT_MONO, 13)

    # Pre-render static background + grid + typography layer at 2x then downsample for crisp AA
    SS = 2
    base = Image.new("RGB", (W * SS, H * SS), (9, 9, 11))
    d = ImageDraw.Draw(base)
    for gx in range(0, W * SS, 72):
        d.line([(gx, 0), (gx, H * SS)], fill=(22, 22, 26), width=1)
    for gy in range(0, H * SS, 72):
        d.line([(0, gy), (W * SS, gy)], fill=(22, 22, 26), width=1)

    d.rounded_rectangle([1, 1, W * SS - 2, H * SS - 2], radius=28, outline=(39, 39, 42), width=2)
    # Corner registration ticks
    m = 44
    tlen = 22
    for cx, cy, sx, sy in [(m, m, 1, 1), (W * SS - m, m, -1, 1), (m, H * SS - m, 1, -1), (W * SS - m, H * SS - m, -1, -1)]:
        d.line([(cx, cy + sy * tlen), (cx, cy), (cx + sx * tlen, cy)], fill=(82, 82, 91), width=2)

    base = base.resize((W, H), Image.Resampling.LANCZOS)
    d = ImageDraw.Draw(base)

    # Typography
    d.rounded_rectangle([58, 42, 294, 72], radius=6, fill=(24, 24, 27), outline=(63, 63, 70), width=1)
    d.text((88, 49), "AVAILABLE FOR ROLES", font=f_badge, fill=(228, 228, 231))
    d.text((56, 94), "Yash Koparde", font=f_title, fill=(250, 250, 250))
    d.text((58, 186), "Full-Stack  ·  AI Systems  ·  Quantum & Web3", font=f_sub, fill=(161, 161, 170))
    d.line([(58, 226), (720, 226)], fill=(39, 39, 42), width=1)
    d.text((58, 244), "Belagavi, India   ·   VTU CSE '28   ·   yashkoparde.vercel.app", font=f_mono, fill=(113, 113, 122))

    cx, cy = 995.0, 150.0
    radius = 104.0

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for i in range(N_FRAMES):
            frame = base.copy()
            draw = ImageDraw.Draw(frame)

            # Blinking status dot & terminal cursor
            phase = i / N_FRAMES
            dot_bright = int(110 + 145 * (0.5 + 0.5 * math.sin(phase * 4 * math.pi)))
            draw.ellipse([70, 52, 79, 61], fill=(dot_bright, dot_bright, dot_bright))
            if (i // 12) % 2 == 0:
                draw.rectangle([588, 245, 597, 261], fill=(212, 212, 216))

            # Rotate 3D geodesic sphere smoothly
            ay = phase * 2.0 * math.pi
            ax = 0.42 + 0.18 * math.sin(phase * 2.0 * math.pi)
            ry = np.array([[math.cos(ay), 0, math.sin(ay)], [0, 1, 0], [-math.sin(ay), 0, math.cos(ay)]])
            rx = np.array([[1, 0, 0], [0, math.cos(ax), -math.sin(ax)], [0, math.sin(ax), math.cos(ax)]])
            rot = verts @ ry.T @ rx.T

            # Depth-sorted wireframe edges
            projected = []
            for vx, vy, vz in rot:
                persp = 3.2 / (3.2 - vz)
                px = cx + vx * radius * persp
                py = cy + vy * radius * persp
                projected.append((px, py, vz))

            edge_depths = []
            for a, b in edges:
                z_mid = 0.5 * (projected[a][2] + projected[b][2])
                edge_depths.append((z_mid, a, b))
            edge_depths.sort(key=lambda item: item[0])

            for z_mid, a, b in edge_depths:
                # Map depth [-1, 1] -> monochrome brightness [36, 235]
                t = max(0.0, min(1.0, (z_mid + 1.0) * 0.5))
                lum = int(34 + (t ** 1.45) * 206)
                draw.line(
                    [(projected[a][0], projected[a][1]), (projected[b][0], projected[b][1])],
                    fill=(lum, lum, min(255, lum + 4)),
                    width=2 if t > 0.68 else 1,
                )

            # Front vertices highlights
            for px, py, vz in projected:
                if vz > 0.25:
                    lum = int(120 + vz * 130)
                    draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(lum, lum, lum))

            out_png = tmp_dir / f"frame_{i:04d}.png"
            frame.save(out_png)
            if i == 12 and preview_out is not None:
                frame.save(preview_out)

        encode_gif(tmp_dir, ASSETS / "hero.gif", FPS)


def build_terminal_gif(preview_out: Path | None = None) -> None:
    W, H = 580, 356
    FPS = 12

    f_hdr = ImageFont.truetype(FONT_MONO, 12)
    f_term = ImageFont.truetype(FONT_MONO, 13.5)

    base = Image.new("RGB", (W, H), (9, 9, 11))
    d = ImageDraw.Draw(base)
    d.rounded_rectangle([0, 0, W - 1, H - 1], radius=12, fill=(9, 9, 11), outline=(39, 39, 42), width=1)
    d.rounded_rectangle([1, 1, W - 2, 36], radius=11, fill=(24, 24, 27))
    d.rectangle([1, 20, W - 2, 36], fill=(24, 24, 27))
    d.line([(1, 36), (W - 2, 36)], fill=(39, 39, 42), width=1)
    for idx, shade in enumerate([(82, 82, 91), (63, 63, 70), (48, 48, 54)]):
        bx = 18 + idx * 18
        d.ellipse([bx, 13, bx + 10, 23], fill=shade)
    d.text((225, 11), "yash@belagavi ~ zsh", font=f_hdr, fill=(161, 161, 170))

    script = [
        ("cmd", "$ whoami"),
        ("out", "Yash Koparde  ·  B.E. CSE '28 @ VTU (8.4/10)"),
        ("cmd", "$ cat work.log"),
        ("out", "Axlero Solutions    | Web Dev Intern (500+ users, -20% load)"),
        ("out", "Berlin Remote Team  | Led 8 devs, shipped 5+ web apps"),
        ("out", "INVICTUS & GDGoC    | Club President & Tech Lead (+40% eng.)"),
        ("cmd", "$ cat awards.txt"),
        ("out", "1st Place  IBM Qiskit Fall Fest '26  (QUANTA)"),
        ("out", "1st Place  VTU Internal SIH 2026     (Group Leader)"),
        ("out", "Top 7/600  IIM Bangalore             (Evidentia)"),
        ("out", "Top 100    Faraway Japan · 11K+      (Parakh)"),
        ("cmd", "$ ./status --open-to-work"),
        ("out", "ready: Full-Stack, Backend & Applied AI roles."),
    ]

    # Build keyframe timeline
    timeline = []  # list of (lines_shown, cursor_line_idx, cursor_x_chars)
    shown = []
    for kind, text in script:
        if kind == "cmd":
            for c in range(1, len(text) + 1):
                cur = shown + [("cmd", text[:c])]
                timeline.append((cur, len(cur) - 1, c))
            for _ in range(3):
                timeline.append((shown + [("cmd", text)], len(shown), len(text)))
            shown = shown + [("cmd", text)]
        else:
            shown = shown + [("out", text)]
            timeline.append((list(shown), -1, 0))
            timeline.append((list(shown), -1, 0))

    # Hold final state with blinking prompt cursor
    for _ in range(30):
        timeline.append((list(shown) + [("cmd", "$ ")], len(shown), 2))

    char_w = 8.12
    line_h = 21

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
                    draw.text((22, y), txt, font=f_term, fill=(161, 161, 170))

                if li == cur_idx and (i % 6 < 4):
                    cx = 22 + int(cur_chars * char_w) + 2
                    draw.rectangle([cx, y + 1, cx + 8, y + 15], fill=(244, 244, 245))

            if cur_idx == -1 and len(lines) > 0 and (i % 6 < 4):
                ly = y0 + (len(lines) - 1) * line_h
                lx = 22 + int(len(lines[-1][1]) * char_w) + 4
                draw.rectangle([lx, ly + 1, lx + 8, ly + 15], fill=(161, 161, 170))

            out_png = tmp_dir / f"frame_{i:04d}.png"
            frame.save(out_png)
            if i == len(timeline) - 1 and preview_out is not None:
                frame.save(preview_out)

        encode_gif(tmp_dir, ASSETS / "terminal.gif", FPS)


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
            glow = np.exp(-((dist / 75.0) ** 2))
            line_lum = (38 + glow * 195).astype(np.uint8)

            arr = np.zeros((H, W, 3), dtype=np.uint8)
            arr[:, :, :] = 12
            arr[4:6, :, 0] = line_lum
            arr[4:6, :, 1] = line_lum
            arr[4:6, :, 2] = line_lum
            Image.fromarray(arr, mode="RGB").save(tmp_dir / f"frame_{i:04d}.png")

        encode_gif(tmp_dir, ASSETS / "divider.gif", FPS)


def build_wave_gif(preview_out: Path | None = None) -> None:
    """Render a sleek 3D perspective monochrome dot-matrix wave ribbon."""
    W, H = 1200, 120
    FPS = 25
    N_FRAMES = 75  # 3.0s exact loop

    nx, nz = 58, 12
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
            # Project far to near
            for zi in range(nz - 1, -1, -1):
                z_val = Z[zi, 0]
                depth_t = 1.0 - (z_val - 0.6) / 2.2
                lum = int(42 + (depth_t ** 1.3) * 195)
                r = 2.4 if depth_t > 0.65 else 1.6
                for xi in range(nx):
                    px = W * 0.5 + (X[zi, xi] / z_val) * 680.0
                    py = 42.0 + ((0.38 - Y[zi, xi]) / z_val) * 115.0
                    if 16 <= px <= W - 16 and 10 <= py <= H - 10:
                        draw.ellipse([px - r, py - r, px + r, py + r], fill=(lum, lum, min(255, lum + 3)))

            out_png = tmp_dir / f"frame_{i:04d}.png"
            frame.save(out_png)
            if i == 0 and preview_out is not None:
                frame.save(preview_out)

        encode_gif(tmp_dir, ASSETS / "wave.gif", FPS)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for old in ASSETS.glob("*"):
        if old.is_file():
            old.unlink()

    scratch = Path(r"C:\Users\yashk\.gemini\antigravity\brain\cc30d48b-9834-48ac-b73e-ac42977ffb06\scratch")
    scratch.mkdir(parents=True, exist_ok=True)

    build_hero_gif(scratch / "hero_preview.png")
    build_terminal_gif(scratch / "terminal_preview.png")
    build_wave_gif(scratch / "wave_preview.png")
    build_divider_gif()

    for f in sorted(ASSETS.glob("*.gif")):
        print(f"{f.name}: {f.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
