"""Render iOS-style app icons (icon + label) for the profile README.

Each icon is its own SVG so it can link somewhere on its own. The label uses one
mid gray because GitHub's theme can differ from the system colour scheme.
"""
import base64, pathlib, re

SRC = pathlib.Path(__file__).parent / 'assets' / 'apps' / 'src'
OUT = pathlib.Path(__file__).parent / 'assets' / 'apps'
W, H, S, X, Y = 132, 164, 108, 12, 12  # canvas, icon size, icon origin

def data(name, mime):
    return f'data:{mime};base64,' + base64.b64encode((SRC / name).read_bytes()).decode()

def squircle(x, y, s):
    # iOS-like continuous corners, approximated with cubic curves.
    r = s * .225; k = r * .6
    return (f'M{x+r} {y}H{x+s-r}C{x+s-r+k} {y} {x+s} {y+r-k} {x+s} {y+r}'
            f'V{y+s-r}C{x+s} {y+s-r+k} {x+s-r+k} {y+s} {x+s-r} {y+s}'
            f'H{x+r}C{x+r-k} {y+s} {x} {y+s-r+k} {x} {y+s-r}'
            f'V{y+r}C{x} {y+r-k} {x+r-k} {y} {x+r} {y}Z')

def icon(slug, label, art, delay=0):
    p = squircle(X, Y, S)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">
  <title>{label}</title>
  <defs>
    <clipPath id="c"><path d="{p}"/></clipPath>
    <filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#000" flood-opacity=".28"/></filter>
    <linearGradient id="gloss" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".18"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>
    <style>
      text{{font-family:-apple-system,BlinkMacSystemFont,'SF Pro Text','Helvetica Neue',Arial,sans-serif;font-size:15px;font-weight:600;fill:#6e7781}}
      .app{{transform-origin:{X + S/2}px {Y + S}px}}
      @media (prefers-reduced-motion:no-preference){{
        .app{{animation:hop 7s ease-in-out {delay}s infinite}}
        @keyframes hop{{0%,82%,100%{{transform:none}}86%{{transform:translateY(-5px) scale(1.04)}}90%{{transform:translateY(0) scale(.99)}}93%{{transform:translateY(-1.5px)}}}}
      }}
    </style>
  </defs>
  <g class="app">
  <path d="{p}" filter="url(#sh)" fill="#000"/>
  <g clip-path="url(#c)">
{art}
    <path d="{p}" fill="url(#gloss)"/>
  </g>
  <path d="{p}" fill="none" stroke="#fff" stroke-opacity=".12" stroke-width="1"/>
  </g>
  <text x="{W/2}" y="{Y+S+30}" text-anchor="middle">{label}</text>
</svg>
'''
    (OUT / f'{slug}.svg').write_text(svg)

def full_image(href):
    return f'    <image x="{X}" y="{Y}" width="{S}" height="{S}" preserveAspectRatio="xMidYMid slice" xlink:href="{href}"/>'

cx, cy = X + S / 2, Y + S / 2
icon('ai-projects', 'AI Projects', full_image(data('penguin.jpg', 'image/jpeg')), delay=-1)
icon('clabe402', 'Clabe402', full_image(data('clabe.png', 'image/png')), delay=-3.5)
# Cards 402: the navbar logo (a dot-matrix card) on white, as in the site header.
logo = (SRC / 'cards402.svg').read_text()
inner = re.sub(r'^\s*<svg[^>]*>|</svg>\s*$', '', logo.strip())
lw = S * .8; lh = lw * 104.2 / 157.4
icon('cards402', 'Cards 402', f'''    <rect x="{X}" y="{Y}" width="{S}" height="{S}" fill="#ffffff"/>
    <g transform="translate({cx - lw/2:.2f} {cy - lh/2:.2f}) scale({lw/157.4:.5f})">{inner}</g>''', delay=-6)
print('ok')
