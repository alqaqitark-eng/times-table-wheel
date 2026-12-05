import sys; sys.path.insert(0, '.')
from wheel import *
W = H = 1400
def single(name, layers, cap, sub, needle=False):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + wall_bg(W, H)
    svg += wheel_group(W/2, H/2-30, 520, layers, needle=needle)
    svg += caption(W, H, cap, sub) + '</svg>'
    save_png(svg, name, W, H)

single('img/01-empty.png', [], 'Empty: a ring of 101 brass pins and one thread, tied to pin 1',
       'Felt-covered disc, 34 cm across, with an oak edge. The spool rests on the felt, held by its thread.', needle=True)
single('img/02-week-one.png', [(2, 25, C1)], 'After one week: 25 stitches',
       'Each finished task was one line. It is still a scribble: the shape has not shown itself yet.')
single('img/03-first-wheel.png', [(2, 100, C1)], 'After about 100 tasks: the lines add up to a heart-shaped curve',
       'Nobody drew that curve. The rule: from the pin you are on, go to its double, counting round 101 pins.')
single('img/04-disc-complete.png', [(2, 100, C1), (3, 100, C2)], 'One disc, 200 tasks: cream cardioid, then a copper nephroid over it',
       'About two months at 3 to 4 tasks a day. Then the disc stays on the wall and a new one starts.')

# contact sheet: the reveal
steps = [10, 25, 40, 60, 80, 100]
CW, CH = 2100, 1500
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{CW}" height="{CH}" viewBox="0 0 {CW} {CH}">' + wall_bg(CW, CH)
for n, s in enumerate(steps):
    col, row = n % 3, n // 3
    cx, cy = 350 + col*700, 400 + row*600
    svg += wheel_group(cx, cy, 255, [(2, s, C1)], detail=1.5, numbers=False)
    svg += f'<text x="{cx}" y="{cy+300}" font-family="{FONT}" font-size="34" fill="#3d3328" text-anchor="middle">{s} stitches</text>'
svg += f'<text x="{CW/2}" y="70" font-family="{FONT}" font-size="46" fill="#3d3328" text-anchor="middle">The reveal: a scribble first, then the curve shows itself around stitch 40</text>'
svg += f'<text x="{CW/2}" y="{CH-30}" font-family="{FONT}" font-size="28" fill="#6a5e4d" text-anchor="middle">Same wheel, same rule (go to the double of the pin you are on), rendered after 10, 25, 40, 60, 80 and 100 tasks.</text></svg>'
save_png(svg, 'img/05-the-reveal.png', CW, CH)

# wall of discs: a year
WW, WH = 2400, 800
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{WW}" height="{WH}" viewBox="0 0 {WW} {WH}">' + wall_bg(WW, WH)
discs = [([(2,100,C1),(3,100,C2)]), ([(2,100,C3),(3,100,C1)]), ([(2,100,C2),(3,100,C3)]), ([(2,100,C1),(3,100,C3)]), ([(2,100,C3),(3,48,C2)]), ([])]
for n, L in enumerate(discs):
    cx = 220 + n*392; cy = 400
    svg += wheel_group(cx, cy, 170, L, numbers=False, detail=1.9)
labels = ['Jan-Feb', 'Mar-Apr', 'May-Jun', 'Jul-Aug', 'Sep-Oct (in progress)', 'Nov-Dec (blank)']
for n, t in enumerate(labels):
    svg += f'<text x="{220+n*392}" y="{400+235}" font-family="{FONT}" font-size="25" fill="#3d3328" text-anchor="middle">{t}</text>'
svg += f'<text x="{WW/2}" y="80" font-family="{FONT}" font-size="46" fill="#3d3328" text-anchor="middle">A year on the wall: six discs, two months each</text>'
svg += f'<text x="{WW/2}" y="{WH-40}" font-family="{FONT}" font-size="28" fill="#6a5e4d" text-anchor="middle">Every finished disc stays up. Nothing is reset, so the wall is the record.</text></svg>'
save_png(svg, 'img/06-a-year-on-the-wall.png', WW, WH)
print('ok')
