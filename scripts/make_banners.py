#!/usr/bin/env python3
"""Generates the animated section banners and project title cards in assets/.

The README text itself is plain Markdown; these SVGs only add the design.
Edit the lists at the bottom, then run:  python3 scripts/make_banners.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "'Segoe UI', Inter, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', Consolas, Menlo, 'DejaVu Sans Mono', monospace"

COMMON = f"""
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#22D3EE"/><stop offset="1" stop-color="#A78BFA"/>
    </linearGradient>
    <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset="0.5" stop-color="#fff" stop-opacity="0.9"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="#1B2742" stroke-width="1"/>
    </pattern>
  </defs>
  <style>
    .sans {{ font-family: {SANS}; }} .mono {{ font-family: {MONO}; }}
    .sweep {{ animation: sweep 3.2s ease-in-out infinite; }}
    @keyframes sweep {{ from {{ transform: translateX(-160px); }} to {{ transform: translateX(1000px); }} }}
    .blink {{ animation: blink 1.6s ease-in-out infinite; }}
    @keyframes blink {{ 50% {{ opacity: .25; }} }}
    @media (prefers-reduced-motion: reduce) {{ .sweep, .blink {{ animation: none; }} }}
  </style>"""


def svg(w, h, label, body, clip=True):
    if clip:
        body = (f'<clipPath id="c"><rect width="{w}" height="{h}" rx="16"/></clipPath>'
                f'<g clip-path="url(#c)">{body}</g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}"><title>{escape(label)}</title>{COMMON}{body}</svg>\n')


def section(fname, num, title, sub):
    W, H = 1000, 92
    tw = 64 + len(title) * 15.5 + 22
    b = f"""
  <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="#0B1020" stroke="#22304D"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="url(#grid)" opacity=".6"/>
  <rect x="0" y="0" width="5" height="{H}" rx="2" fill="url(#g)"/>
  <g class="in">
    <text x="28" y="44" class="mono" font-size="15" font-weight="700" fill="#22D3EE">{escape(num)}</text>
    <text x="64" y="46" class="sans" font-size="28" font-weight="700" fill="#E6EDF7">{escape(title)}</text>
  </g>
  <text x="28" y="74" class="sans in2" font-size="14.5" fill="#94A3B8">{escape(sub)}</text>
  <g>
    <rect x="{tw:.0f}" y="37" width="{W - 28 - tw:.0f}" height="2" rx="1" fill="url(#g)" opacity=".45"/>
    <svg x="{tw:.0f}" y="33" width="{W - 28 - tw:.0f}" height="10" overflow="hidden">
      <rect class="sweep" x="0" y="4" width="160" height="2" fill="url(#sweep)"/>
    </svg>
  </g>"""
    (OUT / fname).write_text(svg(W, H, f"{num} {title}", b), encoding="utf-8")


def project(fname, icon, title, tagline, status, color):
    W, H = 1000, 120
    sw = len(status) * 8.4 + 36
    b = f"""
  <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="#0B1020" stroke="#22304D"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="url(#grid)" opacity=".5"/>
  <circle cx="{W-60}" cy="-10" r="140" fill="{color}" opacity=".08"/>
  <rect x="28" y="28" width="64" height="64" rx="16" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-opacity=".5"/>
  <text x="60" y="71" text-anchor="middle" font-size="30">{icon}</text>
  <g class="in">
    <text x="116" y="62" class="sans" font-size="34" font-weight="700" fill="url(#g)">{escape(title)}</text>
  </g>
  <text x="117" y="90" class="sans in2" font-size="16" fill="#CBD5E1">{escape(tagline)}</text>
  <g transform="translate({W - 28 - sw:.0f} 46)">
    <rect width="{sw:.0f}" height="28" rx="14" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-opacity=".55"/>
    <circle class="blink" cx="15" cy="14" r="4" fill="{color}"/>
    <text x="26" y="18.5" class="mono" font-size="12" font-weight="700" fill="{color}" letter-spacing="1">{escape(status)}</text>
  </g>"""
    (OUT / fname).write_text(svg(W, H, f"{title}: {tagline}", b), encoding="utf-8")


def divider(fname):
    W, H = 1000, 18
    b = """
  <rect x="0" y="8" width="1000" height="2" rx="1" fill="url(#g)" opacity=".35"/>
  <svg x="0" y="4" width="1000" height="10" overflow="hidden"><rect class="sweep" x="0" y="4" width="160" height="2" fill="url(#sweep)"/></svg>"""
    (OUT / fname).write_text(svg(W, H, "divider", b, clip=False), encoding="utf-8")


if __name__ == "__main__":
    for f, n, t, s in [
        ("sec-about.svg", "01", "About me", "Backend first, curious about everything underneath."),
        ("sec-experience.svg", "02", "Experience", "One full-time role and six internships."),
        ("sec-projects.svg", "03", "Featured projects", "Things I've designed and built end to end."),
        ("sec-skills.svg", "04", "Tech stack", "What I use every day, and what I'm learning next."),
        ("sec-activity.svg", "05", "GitHub activity", "Consistency over intensity."),
        ("sec-contact.svg", "06", "Let's connect", "The quickest ways to reach me."),
    ]:
        section(f, n, t, s)
    project("card-skyops.svg", "✈️", "SkyOps", "Fleet health & maintenance monitoring platform", "IN PROGRESS", "#F59E0B")
    project("card-votex.svg", "🗳️", "VoteX", "Secure online voting system", "COMPLETE", "#34D399")
    project("card-zepto.svg", "🛒", "Zepto Clone", "Enterprise e-commerce platform", "ACTIVE", "#22D3EE")
    divider("divider.svg")
    print("done")
