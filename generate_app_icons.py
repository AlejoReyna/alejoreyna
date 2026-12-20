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
# ArtisanalBrew: its favicon cup on a coffee-brown background.
icon('artisanalbrew', 'ArtisanalBrew', f"""    <linearGradient id="g" x2="0" y2="1"><stop stop-color="#a0673d"/><stop offset="1" stop-color="#5a3520"/></linearGradient>
    <rect x="{X}" y="{Y}" width="{S}" height="{S}" fill="url(#g)"/>
    <image x="{X + S*.12:.1f}" y="{Y + S*.14:.1f}" width="{S*.76:.1f}" height="{S*.76:.1f}" xlink:href="{data('artisanalbrew.png', 'image/png')}"/>""", delay=-2.2)

# pkmn-but-in-your-browser: a generic handheld console (no game artwork).
icon('pkmn-browser', 'pkmn browser', f"""    <linearGradient id="g" x2="0" y2="1"><stop stop-color="#ffd84d"/><stop offset="1" stop-color="#f5a623"/></linearGradient>
    <rect x="{X}" y="{Y}" width="{S}" height="{S}" fill="url(#g)"/>
    <g transform="translate({cx} {cy + 2})">
      <rect x="-27" y="-40" width="54" height="80" rx="7" fill="#d9d9de" stroke="#8d8d96" stroke-width="1.5"/>
      <rect x="-20" y="-33" width="40" height="33" rx="3" fill="#4b4f63"/>
      <rect x="-15" y="-28" width="30" height="23" fill="#9bbc0f"/>
      <g fill="#306230"><rect x="-11" y="-14" width="6" height="6"/><rect x="-5" y="-20" width="6" height="12"/><rect x="1" y="-17" width="6" height="9"/><rect x="7" y="-24" width="4" height="16"/></g>
      <path d="M-18 14h5v-5h4v5h5v4h-5v5h-4v-5h-5z" fill="#3a3a44"/>
      <circle cx="10" cy="20" r="4.2" fill="#b0306a"/><circle cx="19" cy="13" r="4.2" fill="#b0306a"/>
      <rect x="-8" y="30" width="7" height="2.5" rx="1.2" fill="#8d8d96"/><rect x="2" y="30" width="7" height="2.5" rx="1.2" fill="#8d8d96"/>
    </g>""", delay=-4.6)

# Oh My SIASE!: a graduation cap for the UANL student portal.
icon('oh-my-siase', 'Oh My SIASE!', f"""    <linearGradient id="g" x2="0" y2="1"><stop stop-color="#1e4fd6"/><stop offset="1" stop-color="#0b2a7a"/></linearGradient>
    <rect x="{X}" y="{Y}" width="{S}" height="{S}" fill="url(#g)"/>
    <g transform="translate({cx} {cy - 4})" fill="#ffc72c">
      <path d="M0-22 38-6 0 10-38-6Z"/>
      <path d="M-22 2V16C-22 24 22 24 22 16V2L0 12Z" fill="#ffd95e"/>
      <path d="M30-3V18" stroke="#ffc72c" stroke-width="3" stroke-linecap="round"/>
      <circle cx="30" cy="21" r="4"/>
    </g>
    <text x="{cx}" y="{Y + S - 14}" text-anchor="middle" style="font-size:13px;font-weight:800;fill:#fff;letter-spacing:.5px">SIASE!</text>""", delay=-5.4)
print('ok')
