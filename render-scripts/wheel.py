import math, cairosvg, os
N = 101
OUT = '/workspace/amin-entries/night/board/out/'
FELT = '#16202c'; OAK = '#c8a26c'; OAK_D = '#a98249'; BRASS = '#d1ad57'
C1 = '#f3e5c8'   # cream, layer 1 (x2: cardioid)
C2 = '#e0824f'   # copper, layer 2 (x3: nephroid)
C3 = '#7fb3c4'   # glacier, spare third colour for the next disc
FONT = 'DejaVu Sans'

def hole(i, cx, cy, r):
    a = -math.pi/2 + 2*math.pi*i/N
    return cx + r*math.cos(a), cy + r*math.sin(a)

def chords(k, upto):
    """Stitch n (1..upto) runs from pin a(n-1) to pin a(n), where a(0)=1 and a(n)=k*a(n-1) mod 101.
    For k=2 and k=3 this visits every pin once and closes at stitch 100: one unbroken thread."""
    out = []; a = 1
    for _ in range(upto):
        b = (a*k) % N
        out.append((a, b)); a = b
    return out

def wheel_group(cx, cy, R, layers, needle=False, numbers=True, rim=True, detail=1.0):
    """layers: list of (k, count, colour). R = outer radius of the felt disc in px."""
    rr = R*0.794           # hole circle radius
    g = []
    if rim:
        g.append(f'<circle cx="{cx+R*0.03}" cy="{cy+R*0.045}" r="{R*1.05}" fill="#000" opacity="0.10"/>')
        g.append(f'<circle cx="{cx+R*0.015}" cy="{cy+R*0.025}" r="{R*1.04}" fill="#000" opacity="0.12"/>')
        g.append(f'<circle cx="{cx}" cy="{cy}" r="{R*1.03}" fill="{OAK}"/>')
        g.append(f'<circle cx="{cx}" cy="{cy}" r="{R*1.03}" fill="none" stroke="{OAK_D}" stroke-width="{R*0.006}"/>')
        for j in range(26):   # faint grain rings
            rad = R*(1.0+ (j%5)*0.006)
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{FELT}"/>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.995}" fill="none" stroke="#000" stroke-opacity="0.35" stroke-width="{R*0.01}"/>')
    sw = max(0.6, R*0.0021*detail)
    for (k, count, col) in layers:
        for (i, j) in chords(k, count):
            x1, y1 = hole(i, cx, cy, rr); x2, y2 = hole(j, cx, cy, rr)
            g.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{col}" stroke-opacity="0.78" stroke-width="{sw:.2f}" stroke-linecap="round"/>')
    for i in range(N):
        x, y = hole(i, cx, cy, rr)
        big = (i % 5 == 0)
        g.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{R*(0.0085 if big else 0.0058):.2f}" fill="{BRASS}"/>')
        if numbers and big and R > 250 and i < 100:
            xl, yl = hole(i, cx, cy, rr + R*0.075)
            g.append(f'<text x="{xl:.1f}" y="{yl+R*0.012:.1f}" font-family="{FONT}" font-size="{R*0.032:.1f}" fill="#b7ab93" text-anchor="middle">{i}</text>')
    if needle:   # thread tied to pin 1, running to a small spool that rests inside the ring
        x, y = hole(1, cx, cy, rr)
        sx, sy = cx + R*0.16, cy - R*0.50
        g.append(f'<path d="M{x:.1f},{y:.1f} C{x+R*0.02:.1f},{y+R*0.10:.1f} {sx+R*0.02:.1f},{sy-R*0.14:.1f} {sx:.1f},{sy:.1f}" stroke="{C1}" stroke-width="{R*0.005}" fill="none"/>')
        g.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{R*0.045}" fill="{C1}"/><circle cx="{sx:.1f}" cy="{sy:.1f}" r="{R*0.045}" fill="none" stroke="#bfae8c" stroke-width="{R*0.006}"/><circle cx="{sx:.1f}" cy="{sy:.1f}" r="{R*0.016}" fill="{FELT}"/>')
    return '\n'.join(g)

def save_png(svg, name, w, h):
    open(OUT + name.replace('.png', '.svg'), 'w').write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=OUT + name, output_width=w, output_height=h)

def wall_bg(w, h):
    return (f'<defs><linearGradient id="w" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eee6da"/><stop offset="1" stop-color="#ddd2c1"/></linearGradient>'
            f'<linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b08a58"/><stop offset="1" stop-color="#8e6c40"/></linearGradient></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#w)"/>')

def caption(w, h, text, sub=None, size=34):
    s = f'<text x="{w/2}" y="{h-58 if sub else h-40}" font-family="{FONT}" font-size="{size}" fill="#3d3328" text-anchor="middle">{text}</text>'
    if sub:
        s += f'<text x="{w/2}" y="{h-22}" font-family="{FONT}" font-size="{size*0.62:.0f}" fill="#6a5e4d" text-anchor="middle">{sub}</text>'
    return s
