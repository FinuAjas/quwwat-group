"""Draws the placeholder artwork for Good Hope Luxury Builders: two residential towers at dusk over a pool.

There are no photographs or renders of Good Hope yet, so this illustration stands in for them.
It writes assets/img/good-hope/good-hope-dusk.svg (1920 x 1200). Re-run after changing anything below;
the random seed keeps the lit windows the same between runs.
"""
import math
import random
from pathlib import Path

random.seed(11)
W, H = 1920, 1200
GROUND = 830      # top of the podium the towers stand on
PLAZA = 930       # pool edge / plaza level
OUT = Path(__file__).resolve().parent.parent / "assets" / "img" / "good-hope" / "good-hope-dusk.svg"

parts = []
add = parts.append


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


# ---------------------------------------------------------------- defs
add(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<title>Good Hope Luxury Builders (illustration)</title>
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="{PLAZA}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#040d1e"/>
    <stop offset=".38" stop-color="#0b2445"/>
    <stop offset=".62" stop-color="#1f4370"/>
    <stop offset=".78" stop-color="#5d6a8c"/>
    <stop offset=".88" stop-color="#c58f63"/>
    <stop offset=".96" stop-color="#f0c48c"/>
  </linearGradient>
  <radialGradient id="sun" cx="1600" cy="905" r="640" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#ffe0a8" stop-opacity=".75"/>
    <stop offset=".35" stop-color="#f3b070" stop-opacity=".28"/>
    <stop offset="1" stop-color="#f3b070" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="hills" x1="0" y1="760" x2="0" y2="{PLAZA}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#2a3f60"/>
    <stop offset="1" stop-color="#3d4c68"/>
  </linearGradient>
  <linearGradient id="hills2" x1="0" y1="800" x2="0" y2="{PLAZA}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#18294a"/>
    <stop offset="1" stop-color="#22324f"/>
  </linearGradient>
  <linearGradient id="bodyA" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#081a31"/>
    <stop offset=".7" stop-color="#0d2443"/>
    <stop offset="1" stop-color="#1a3558"/>
  </linearGradient>
  <linearGradient id="bodyB" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#0a1c35"/>
    <stop offset="1" stop-color="#1d3a5f"/>
  </linearGradient>
  <linearGradient id="lit" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffe3b0"/>
    <stop offset="1" stop-color="#f4a95c"/>
  </linearGradient>
  <linearGradient id="lit2" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff0d2"/>
    <stop offset="1" stop-color="#ffc77e"/>
  </linearGradient>
  <linearGradient id="dark" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#1b3a63"/>
    <stop offset=".55" stop-color="#0b1d36"/>
    <stop offset="1" stop-color="#0e2442"/>
  </linearGradient>
  <linearGradient id="rim" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#f6c07c" stop-opacity="0"/>
    <stop offset="1" stop-color="#f6c07c" stop-opacity=".55"/>
  </linearGradient>
  <linearGradient id="lobby" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffe6b8"/>
    <stop offset="1" stop-color="#e9a25a"/>
  </linearGradient>
  <linearGradient id="water" x1="0" y1="{PLAZA}" x2="0" y2="{H}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#13325a"/>
    <stop offset=".45" stop-color="#0a1f3b"/>
    <stop offset="1" stop-color="#050f22"/>
  </linearGradient>
  <linearGradient id="haze" x1="0" y1="640" x2="0" y2="{PLAZA}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#f2c48d" stop-opacity="0"/>
    <stop offset="1" stop-color="#f2c48d" stop-opacity=".16"/>
  </linearGradient>
  <radialGradient id="vignette" cx=".5" cy=".46" r=".75">
    <stop offset=".55" stop-color="#020814" stop-opacity="0"/>
    <stop offset="1" stop-color="#020814" stop-opacity=".62"/>
  </radialGradient>
  <radialGradient id="glow">
    <stop offset="0" stop-color="#ffd697" stop-opacity=".9"/>
    <stop offset="1" stop-color="#ffd697" stop-opacity="0"/>
  </radialGradient>
  <filter id="reflect" x="-5%" y="-5%" width="110%" height="110%">
    <feGaussianBlur stdDeviation="1.6 7"/>
  </filter>
  <clipPath id="pool"><rect x="0" y="{PLAZA + 8}" width="{W}" height="{H - PLAZA - 8}"/></clipPath>
</defs>
''')

# ---------------------------------------------------------------- sky
add(f'<rect width="{W}" height="{PLAZA + 10}" fill="url(#sky)"/>')
add(f'<rect width="{W}" height="{PLAZA + 10}" fill="url(#sun)"/>')
stars = []
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(0, 430) ** 1.0
    r = random.choice([0.7, 0.9, 1.1, 1.4])
    stars.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" opacity="{random.uniform(.25, .8):.2f}"/>')
add(f'<g fill="#fff">{"".join(stars)}</g>')


def ridge(y0, amp, step, color, seed):
    rnd = random.Random(seed)
    pts = [(0, y0)]
    x, y = 0, y0
    while x < W:
        x += step * rnd.uniform(.6, 1.4)
        y = min(PLAZA - 6, max(y0 - amp, y + rnd.uniform(-amp, amp) * .5))
        pts.append((min(x, W), y))
    d = "M0 " + f(PLAZA + 10) + " " + " ".join(f"L{f(px)} {f(py)}" for px, py in pts) + f" L{W} {PLAZA + 10} Z"
    return f'<path d="{d}" fill="{color}"/>'


add(ridge(800, 46, 70, "url(#hills)", 3))
add(ridge(850, 28, 50, "url(#hills2)", 5))
# a few distant lights along the far ridge
add('<g fill="#ffd9a0">' + "".join(
    f'<circle cx="{f(random.uniform(0, W))}" cy="{f(random.uniform(868, 905))}" r="{random.choice([0.8, 1, 1.3])}" opacity="{random.uniform(.35, .85):.2f}"/>'
    for _ in range(46)) + "</g>")
add(f'<rect y="640" width="{W}" height="{PLAZA - 630}" fill="url(#haze)"/>')


# ---------------------------------------------------------------- towers
def tower(x0, x1, top, floor_h, unit_w, lit_p, body, crown_inset, seed, rim=True):
    """A residential tower: glazed floors between ivory balcony slabs, vertical fins, a set-back crown."""
    rnd = random.Random(seed)
    g = [f'<rect x="{x0}" y="{top}" width="{x1 - x0}" height="{GROUND - top}" fill="url(#{body})"/>']
    floors = int((GROUND - top - 70) // floor_h)
    body_top = GROUND - floors * floor_h
    n_units = int((x1 - x0 - 12) // unit_w)
    left = x0 + ((x1 - x0) - n_units * unit_w) / 2
    for fl in range(floors):
        y = GROUND - (fl + 1) * floor_h
        # apartments are 3 glass panels wide; each is lit or dark as a whole
        u = 0
        while u < n_units:
            span = min(n_units - u, rnd.choice([2, 3, 3, 4]))
            lit = rnd.random() < lit_p
            for k in range(span):
                px = left + (u + k) * unit_w + 1.5
                pw = unit_w - 3
                if lit:
                    grad = "lit2" if rnd.random() < .25 else "lit"
                    op = rnd.uniform(.62, 1)
                    g.append(f'<rect x="{f(px)}" y="{f(y + 6)}" width="{f(pw)}" height="{f(floor_h - 12)}" fill="url(#{grad})" opacity="{op:.2f}"/>')
                    if rnd.random() < .35:  # a drawn curtain
                        g.append(f'<rect x="{f(px)}" y="{f(y + 6)}" width="{f(pw * rnd.uniform(.3, .6))}" height="{f(floor_h - 12)}" fill="#3a2a1e" opacity=".55"/>')
                else:
                    g.append(f'<rect x="{f(px)}" y="{f(y + 6)}" width="{f(pw)}" height="{f(floor_h - 12)}" fill="url(#dark)" opacity=".95"/>')
            u += span
        # glass balustrade and the slab edge
        g.append(f'<rect x="{x0 - 12}" y="{f(y + floor_h - 16)}" width="{x1 - x0 + 24}" height="11" fill="#bcd3f0" opacity=".07"/>')
        g.append(f'<rect x="{x0 - 12}" y="{f(y + floor_h - 16)}" width="{x1 - x0 + 24}" height="1.2" fill="#e8eef8" opacity=".28"/>')
        g.append(f'<rect x="{x0 - 12}" y="{f(y + floor_h - 5)}" width="{x1 - x0 + 24}" height="5" fill="#eadfcb"/>')
        g.append(f'<rect x="{x0 - 12}" y="{f(y + floor_h)}" width="{x1 - x0 + 24}" height="2" fill="#7d6f5c" opacity=".7"/>')
    # vertical fins every few panels
    for k in range(0, n_units + 1, 3):
        fx = left + k * unit_w - 3
        g.append(f'<rect x="{f(fx)}" y="{body_top}" width="6" height="{GROUND - body_top}" fill="#d9ccb6" opacity=".55"/>')
    # crown: a set-back penthouse floor with a pergola and roof garden
    cx0, cx1 = x0 + crown_inset, x1 - crown_inset
    g.append(f'<rect x="{cx0}" y="{top}" width="{cx1 - cx0}" height="{body_top - top}" fill="url(#{body})"/>')
    g.append(f'<rect x="{cx0 + 14}" y="{top + 22}" width="{cx1 - cx0 - 28}" height="{body_top - top - 34}" fill="url(#lit)" opacity=".85"/>')
    for k in range(int((cx1 - cx0 - 28) // 26) + 1):
        g.append(f'<rect x="{f(cx0 + 14 + k * 26)}" y="{top + 22}" width="2.5" height="{body_top - top - 34}" fill="#2b2117" opacity=".6"/>')
    g.append(f'<rect x="{cx0 - 18}" y="{top}" width="{cx1 - cx0 + 36}" height="7" fill="#eadfcb"/>')
    for k in range(int((cx1 - cx0 + 36) // 18) + 1):
        g.append(f'<rect x="{f(cx0 - 18 + k * 18)}" y="{top - 18}" width="3" height="18" fill="#eadfcb" opacity=".8"/>')
    g.append(f'<rect x="{cx0 - 18}" y="{top - 20}" width="{cx1 - cx0 + 36}" height="4" fill="#eadfcb" opacity=".85"/>')
    g.append(f'<rect x="{x0 - 12}" y="{body_top - 6}" width="{x1 - x0 + 24}" height="6" fill="#eadfcb"/>')
    if rim:  # warm light from the setting sun on the right-hand edge
        g.append(f'<rect x="{x1 - 70}" y="{top}" width="70" height="{GROUND - top}" fill="url(#rim)" opacity=".7"/>')
    return "".join(g)


def palm_silhouette(x, base, height, lean, scale, seed, color="#030a17"):
    rnd = random.Random(seed)
    # trunk: a tapered curve
    cx, cy = x + lean, base - height
    ctrl = (x + lean * .15, base - height * .55)
    left, right = [], []
    steps = 24
    for i in range(steps + 1):
        t = i / steps
        px = (1 - t) ** 2 * x + 2 * (1 - t) * t * ctrl[0] + t * t * cx
        py = (1 - t) ** 2 * base + 2 * (1 - t) * t * ctrl[1] + t * t * cy
        dx = 2 * (1 - t) * (ctrl[0] - x) + 2 * t * (cx - ctrl[0])
        dy = 2 * (1 - t) * (ctrl[1] - base) + 2 * t * (cy - ctrl[1])
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        w = (9 - 4.5 * t) * scale
        left.append((px + nx * w, py + ny * w))
        right.append((px - nx * w, py - ny * w))
    pts = left + right[::-1]
    out = [f'<path d="M{" L".join(f"{f(a)} {f(b)}" for a, b in pts)} Z" fill="{color}"/>']
    # fronds: arched, drooping, with feathered edges
    angles = [-172, -150, -128, -104, -80, -58, -34, -12, 8, 196, 214]
    for a in angles:
        a = math.radians(a + rnd.uniform(-8, 8))
        length = rnd.uniform(150, 205) * scale
        lift = rnd.uniform(30, 55) * scale
        ex, ey = cx + math.cos(a) * length, cy + math.sin(a) * length * .35 + length * .7
        mx, my = cx + math.cos(a) * length * .5, cy + math.sin(a) * length * .5 - lift
        top_edge, bottom_edge = [], []
        steps = 28
        for i in range(steps + 1):
            t = i / steps
            px = (1 - t) ** 2 * cx + 2 * (1 - t) * t * mx + t * t * ex
            py = (1 - t) ** 2 * cy + 2 * (1 - t) * t * my + t * t * ey
            dx = 2 * (1 - t) * (mx - cx) + 2 * t * (ex - mx)
            dy = 2 * (1 - t) * (my - cy) + 2 * t * (ey - my)
            n = math.hypot(dx, dy) or 1
            nx, ny = -dy / n, dx / n
            w = math.sin(math.pi * min(1, t * 1.1)) * 13 * scale
            if i % 2:
                w *= .55  # leaflet notches
            top_edge.append((px + nx * w, py + ny * w))
            bottom_edge.append((px - nx * w * .8, py - ny * w * .8))
        pts = top_edge + bottom_edge[::-1]
        out.append(f'<path d="M{" L".join(f"{f(a)} {f(b)}" for a, b in pts)} Z" fill="{color}"/>')
    out.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(10 * scale)}" fill="{color}"/>')
    return "".join(out)


city = []
# tower B (behind, right): pushed back with a navy veil
city.append(tower(1420, 1740, 330, 33, 26, .42, "bodyB", 34, seed=21))
city.append('<rect x="1400" y="300" width="360" height="540" fill="#0a1f3b" opacity=".22"/>')
# tower A (front, left)
city.append(tower(860, 1290, 150, 36, 28, .56, "bodyA", 46, seed=7))
# podium with the lobby, canopy and sign
city.append(f'<rect x="730" y="{GROUND}" width="1100" height="{PLAZA - GROUND}" fill="#0b1c34"/>')
city.append(f'<rect x="730" y="{GROUND}" width="1100" height="5" fill="#eadfcb"/>')
city.append(f'<rect x="918" y="874" width="320" height="{PLAZA - 874}" fill="url(#lobby)" opacity=".95"/>')
for k in range(11):
    city.append(f'<rect x="{918 + k * 32}" y="874" width="2.5" height="{PLAZA - 874}" fill="#3b2a18" opacity=".55"/>')
city.append('<rect x="896" y="866" width="364" height="8" fill="#eadfcb"/>')
city.append('<text x="1078" y="856" text-anchor="middle" font-family="Georgia, \'Times New Roman\', serif" font-size="17" letter-spacing="7" fill="#f6dcae">GOOD HOPE</text>')
city.append(f'<rect x="1450" y="880" width="260" height="{PLAZA - 880}" fill="url(#lobby)" opacity=".55"/>')
for k in range(9):
    city.append(f'<rect x="{1450 + k * 32}" y="880" width="2.5" height="{PLAZA - 880}" fill="#3b2a18" opacity=".5"/>')
# roof garden between the towers
for k in range(9):
    tx = 1300 + k * 13 + random.uniform(-3, 3)
    r = random.uniform(9, 15)
    city.append(f'<circle cx="{f(tx)}" cy="{f(GROUND - r * .6)}" r="{f(r)}" fill="#071425"/>')
# plaza lights
for k in range(26):
    lx = 750 + k * 42
    city.append(f'<circle cx="{lx}" cy="{PLAZA - 6}" r="9" fill="url(#glow)" opacity=".6"/><circle cx="{lx}" cy="{PLAZA - 6}" r="1.6" fill="#fff3d6"/>')
city.append(f'<rect y="{PLAZA - 2}" width="{W}" height="10" fill="#0a1628"/>')

add('<g id="city">' + "".join(city) + "</g>")

# ---------------------------------------------------------------- pool and reflection
add(f'<rect y="{PLAZA + 8}" width="{W}" height="{H - PLAZA - 8}" fill="url(#water)"/>')
add(f'<g clip-path="url(#pool)" opacity=".42" filter="url(#reflect)"><use href="#city" transform="matrix(1 0 0 -1 0 {2 * (PLAZA + 8)})"/></g>')
ripples = []
for _ in range(150):
    t = random.random() ** 1.6
    y = PLAZA + 14 + t * (H - PLAZA - 20)
    x = random.uniform(-40, W)
    ln = random.uniform(30, 260) * (0.6 + t)
    warm = 840 < x < 1780 and random.random() < .7
    color = "#ffd59a" if warm else "#9cb8de"
    ripples.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(ln)}" height="{f(1 + t * 1.6)}" fill="{color}" opacity="{random.uniform(.06, .3):.2f}"/>')
add("<g>" + "".join(ripples) + "</g>")
add(f'<rect y="{PLAZA + 6}" width="{W}" height="3" fill="#d9c9ad" opacity=".75"/>')

# ---------------------------------------------------------------- foreground palms and planting
shrubs = []
for k in range(60):
    sx = random.uniform(-20, W + 20)
    if 680 < sx < 1840:
        continue
    r = random.uniform(16, 40)
    shrubs.append(f'<ellipse cx="{f(sx)}" cy="{f(PLAZA + 12)}" rx="{f(r * 1.3)}" ry="{f(r)}" fill="#030a17"/>')
add("<g>" + "".join(shrubs) + "</g>")
add(palm_silhouette(170, PLAZA + 40, 650, 70, 1.25, 1))
add(palm_silhouette(360, PLAZA + 30, 460, -30, 1.0, 2))
add(palm_silhouette(640, PLAZA + 26, 300, 24, .78, 4))
add(palm_silhouette(1880, PLAZA + 40, 620, -80, 1.2, 3))

add(f'<rect width="{W}" height="{H}" fill="url(#vignette)"/>')
add("</svg>")

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("\n".join(parts), encoding="utf-8")
print(OUT, round(OUT.stat().st_size / 1024), "KB")
