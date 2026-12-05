import sys, math, subprocess; sys.path.insert(0, '.')
from wheel import *
from PIL import Image
# ---- stitch path diagram
W, H = 1500, 1000
cx, cy, R = 400, 480, 360
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + wall_bg(W, H)
svg += wheel_group(cx, cy, R, [(2, 7, C1)], numbers=False, rim=False, detail=2.4)
rr = R*0.794
x27, y27 = hole(27, cx, cy, rr); x54, y54 = hole(54, cx, cy, rr); x7, y7 = hole(7, cx, cy, rr)
svg += f'<line x1="{x27:.1f}" y1="{y27:.1f}" x2="{x54:.1f}" y2="{y54:.1f}" stroke="{C2}" stroke-width="5" stroke-linecap="round"/>'
svg += f'<path d="M{x54:.1f},{y54:.1f} L{x7:.1f},{y7:.1f}" stroke="#9fb7d0" stroke-width="3.5" stroke-dasharray="14 10" fill="none"/>'
for (x, y) in (x27, y27), (x54, y54), (x7, y7):
    svg += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="none" stroke="#fff" stroke-width="3"/>'
def tx(x, y, t, size=30, fill='#3d3328', anchor='start', w=''):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" {w}>{t}</text>'
svg += tx(x27-20, y27+44, 'pin 27', 28, '#f3e5c8', 'end') + tx(x54+26, y54-20, 'pin 54', 28, '#f3e5c8') + tx(x7+26, y7+34, 'pin 7', 28, '#f3e5c8')
lx = 800
svg += tx(lx, 140, 'One stitch: task number 8', 40, w='font-weight="bold"')
steps = ['1. The thread is wrapped round pin 27.', '   Task 7 left it there.',
         '2. Double 27: 54. Pull the thread taut', '   across the face to pin 54 (solid copper).',
         '3. Loop it once round pin 54. Let go.', '   That is the whole stitch.',
         '4. The thread now rests on pin 54.', '   Next time: 54 x 2 = 108, minus 101 = 7.', '   Dashed blue shows that next stitch.',
         '', 'Count past 100 and carry on from 0.']
for n, s in enumerate(steps):
    svg += tx(lx, 215 + n*52, s, 29)
svg += tx(W/2, H-36, 'Rule for the whole board: from the pin you are on, go to its double, counting round a ring of 101 pins.', 26, '#6a5e4d', 'middle')
svg += '</svg>'
save_png(svg, 'img/07-one-stitch.png', W, H)

# ---- A3 template (1:1, mm)
M = 3.7795275591  # px per mm at 96 dpi
Wm, Hm = 297, 420
cxm, cym, Rm = Wm/2, 178, 135.0
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wm}mm" height="{Hm}mm" viewBox="0 0 {Wm} {Hm}"><rect width="{Wm}" height="{Hm}" fill="#fff"/>']
parts.append(f'<circle cx="{cxm}" cy="{cym}" r="{Rm}" fill="none" stroke="#bbb" stroke-width="0.2"/>')
parts.append(f'<line x1="{cxm-6}" y1="{cym}" x2="{cxm+6}" y2="{cym}" stroke="#000" stroke-width="0.3"/><line x1="{cxm}" y1="{cym-6}" x2="{cxm}" y2="{cym+6}" stroke="#000" stroke-width="0.3"/>')
for i in range(N):
    a = -math.pi/2 + 2*math.pi*i/N
    x, y = cxm + Rm*math.cos(a), cym + Rm*math.sin(a)
    parts.append(f'<line x1="{x-1.6:.2f}" y1="{y:.2f}" x2="{x+1.6:.2f}" y2="{y:.2f}" stroke="#000" stroke-width="0.25"/><line x1="{x:.2f}" y1="{y-1.6:.2f}" x2="{x:.2f}" y2="{y+1.6:.2f}" stroke="#000" stroke-width="0.25"/>')
    rl = Rm + (6 if i % 2 == 0 else 10)
    xl, yl = cxm + rl*math.cos(a), cym + rl*math.sin(a)
    parts.append(f'<text x="{xl:.2f}" y="{yl+1.1:.2f}" font-family="{FONT}" font-size="{3.0 if i%5 else 3.6}" fill="#000" text-anchor="middle" {"font-weight=\"bold\"" if i%5==0 else ""}>{i}</text>')
parts.append(f'<text x="{Wm/2}" y="355" font-family="{FONT}" font-size="6" text-anchor="middle" font-weight="bold">Times-table wheel: 101 pins on a 270 mm ring</text>')
parts.append(f'<text x="{Wm/2}" y="364" font-family="{FONT}" font-size="4" text-anchor="middle">Print at 100% (no fit to page) on A3. Check the ruler below is exactly 100 mm.</text>')
parts.append(f'<text x="{Wm/2}" y="371" font-family="{FONT}" font-size="4" text-anchor="middle">Tape it to the felt-covered 9 mm plywood disc, centre on the cross, prick each cross with an awl, then pilot-drill 1 mm, 7 mm deep.</text>')
parts.append(f'<line x1="{Wm/2-50}" y1="388" x2="{Wm/2+50}" y2="388" stroke="#000" stroke-width="0.5"/><line x1="{Wm/2-50}" y1="385" x2="{Wm/2-50}" y2="391" stroke="#000" stroke-width="0.5"/><line x1="{Wm/2+50}" y1="385" x2="{Wm/2+50}" y2="391" stroke="#000" stroke-width="0.5"/>')
parts.append(f'<text x="{Wm/2}" y="398" font-family="{FONT}" font-size="4" text-anchor="middle">100 mm</text></svg>')
tpl = '\n'.join(parts)
open(OUT + 'template-wheel-101-A3.svg', 'w').write(tpl)
import cairosvg
cairosvg.svg2pdf(bytestring=tpl.encode(), write_to=OUT + 'template-wheel-101-A3.pdf')
cairosvg.svg2png(bytestring=tpl.encode(), write_to='/tmp/tpl.png', output_width=900)

# ---- reveal gif
frames = []
for s in range(0, 101, 2):
    sv = f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="640" viewBox="0 0 600 640">' + wall_bg(600, 640) + wheel_group(300, 300, 270, [(2, s, C1)], numbers=False, detail=2.2)
    sv += f'<text x="300" y="625" font-family="{FONT}" font-size="26" fill="#3d3328" text-anchor="middle">{s} of 100 tasks done</text></svg>'
    cairosvg.svg2png(bytestring=sv.encode(), write_to='/tmp/f.png'); frames.append(Image.open('/tmp/f.png').convert('RGB').quantize(128))
frames += [frames[-1]] * 20
frames[0].save(OUT + 'img/08-reveal.gif', save_all=True, append_images=frames[1:], duration=[90]*(len(frames)-20)+[100]*20, loop=0, optimize=True)

# ---- thread budget
def total(k, Rmm=135.0):
    def pos(i):
        a = 2*math.pi*i/N; return Rmm*math.sin(a), -Rmm*math.cos(a)
    t = 0
    for (p, q) in chords(k, 100):
        (x1, y1), (x2, y2) = pos(p), pos(q); t += math.hypot(x2-x1, y2-y1)
    return t/1000
for k in (2, 3):
    print('k', k, 'chord length m', round(total(k), 2))
print('spacing mm', 2*math.pi*135/N)
