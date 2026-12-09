"""Generate schematic STORM figures, not experimental measurements.

Standard-library only. Fixed seeds make all conceptual assets reproducible.
Original experimental images are separately extracted, unchanged, from TIPE slides.
"""
from pathlib import Path
from math import sin, pi
from random import Random

OUT = Path(__file__).resolve().parents[1] / 'public/media/microscopy'
OUT.mkdir(parents=True, exist_ok=True)
rng = Random(2022)
points = []
for branch in range(3):
    for i in range(95):
        t = i / 94
        x = 30 + t * 340
        y = 60 + branch * 48 + 44 * sin(t * pi * 1.5 + branch * .8)
        points.append((x + rng.gauss(0, 1.2), y + rng.gauss(0, 1.2)))
active = [19, 67, 122, 177, 223, 273]

def circle(x, y, r, color, opacity=1):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{color}" opacity="{opacity}"/>'

for mode in ('overlap', 'sparse', 'localized'):
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="480" viewBox="0 0 400 240">',
             '<defs><filter id="blur" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="6"/></filter></defs>',
             '<rect width="400" height="240" fill="#112628"/>']
    if mode == 'overlap':
        parts.append('<g filter="url(#blur)">')
        parts.extend(circle(x, y, 7, '#c5e8c5', .4) for x, y in points)
        parts.append('</g>')
    elif mode == 'sparse':
        parts.extend(circle(x, y, 1.6, '#55726a', .45) for x, y in points)
        for index in active:
            x, y = points[index]
            parts.extend(['<g filter="url(#blur)">', circle(x, y, 10, '#d7ecc2'), '</g>', circle(x, y, 2.5, '#f7f3d9')])
    else:
        parts.extend(circle(x, y, 1.7, '#c2dec1', .9) for x, y in points)
        for index in active:
            x, y = points[index]
            parts.append(f'<path d="M{x-7:.2f} {y:.2f}h14 M{x:.2f} {y-7:.2f}v14" stroke="#e9b780" stroke-width="1.3"/>')
    parts.append('</svg>')
    (OUT / f'{mode}.svg').write_text('\n'.join(parts))

# Gallery cover uses the same illustrative geometry, transitioning from blur to localizations.
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1200" viewBox="0 0 960 600">',
         '<defs><filter id="glow"><feGaussianBlur stdDeviation="7"/></filter><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#1d3434"/><stop offset="1" stop-color="#0d171d"/></linearGradient><clipPath id="left"><rect x="0" y="0" width="480" height="600"/></clipPath><clipPath id="right"><rect x="480" y="0" width="480" height="600"/></clipPath></defs>',
         '<rect width="960" height="600" fill="url(#bg)"/>',
         '<g fill="#e3e9d8" font-family="Arial,sans-serif" text-anchor="middle"><text x="480" y="63" font-size="38" letter-spacing="5">STORM</text><text x="480" y="100" font-size="16" letter-spacing="2">MICROSCOPY &amp; RECONSTRUCTION</text></g>',
         '<g stroke="#aec6bc" opacity=".13"><path d="M30 132H930 M30 508H930 M480 155V485"/></g>',
         '<g clip-path="url(#left)" filter="url(#glow)">']
for x, y in points:
    parts.append(circle(x * 2.4, y * 1.65 + 90, 10, '#bad8b5', .65))
parts.extend(['</g>', '<g clip-path="url(#right)">'])
for x, y in points:
    parts.append(circle(x * 2.4, y * 1.65 + 90, 2.5, '#d3e7c7', .94))
parts.append('</g>')
for index in [177, 223, 273]:
    x, y = points[index]
    x, y = x*2.4, y*1.65+90
    parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="14" fill="none" stroke="#e9b780" stroke-width="1.4"/>')
parts.extend(['<g fill="#bdc9bd" font-family="Arial,sans-serif" text-anchor="middle"><text x="480" y="546" font-size="18">INSTITUT IMAGINE · INSTITUT PASTEUR</text><text x="480" y="578" font-size="13" letter-spacing="2">PARIS / ILLUSTRATIVE LOCALIZATIONS</text></g>', '</svg>'])
(OUT / 'cover.svg').write_text('\n'.join(parts))
print('Generated three STORM diagrams and the gallery cover.')
