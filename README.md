# The Times-Table Wheel

A progress-tracking board you update by hand, drawn with one unbroken thread.

> Made for a paid Taskmarket bounty (TSK-5A5FJXTN, "physical progress-tracking board"). The pictures are renders drawn by script from the real rule, not photos: nothing here has been built yet.

![The empty board](img/01-empty.png)

**The rule:** 101 brass pins stand in a ring on a dark felt disc. Every finished task, you take the thread from the pin you are on to **double that pin number** (counting round the ring, so 54 doubles to 7), loop it once round that pin, and let go. After 100 tasks the thread has visited every pin once and lands back where it started. The lines have drawn a cardioid, a heart-shaped curve, and nobody drew it.

| After a week | After about a month | One disc, two layers |
| --- | --- | --- |
| ![25 stitches](img/02-week-one.png) | ![100 stitches](img/03-first-wheel.png) | ![200 stitches](img/04-disc-complete.png) |

![The reveal](img/05-the-reveal.png)

![One stitch](img/07-one-stitch.png)

![A year on the wall](img/06-a-year-on-the-wall.png)

[Animated reveal (GIF)](img/08-reveal.gif)

## Files

| File | What it is |
| --- | --- |
| `template-wheel-101-A3.pdf` / `.svg` | The drilling template, 1:1 on A3: 101 pin marks on a 270 mm ring. Print at 100% and check the 100 mm ruler. |
| `stitch-order-x2.txt`, `stitch-order-x3.txt` | The 100 stitches of each layer, in order, to tick off. |
| `img/` | The renders, as PNG and SVG. |
| `render-scripts/` | The Python that draws them (cairosvg, Pillow). |

## The maths in two lines

Doubling modulo 101 visits all 100 pins before it comes back to 1, and so does tripling (checked by script). That is what lets one thread cover a whole layer without ever being cut or turned over. Multiplying by 4 or 5 would not: they cycle after 50 and 25 pins.

Entry text and build notes are in the Taskmarket submission.
