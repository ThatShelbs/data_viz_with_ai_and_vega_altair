# Draws the opening banner for every notebook and saves it to images/.
# Run from the repo root:  uv run python scripts/make_banners.py
#
# Each banner is a hand-written SVG turned into a PNG by vl-convert
# (the same tool Altair uses to save charts), so no extra installs are needed.
# To add a notebook, add one entry to BANNERS and run the script again.

import vl_convert as vlc

FONT = "Segoe UI, Helvetica Neue, Arial, sans-serif"
VIRIDIS = ["#440154", "#482878", "#3E4A89", "#31688E", "#26828E",
           "#1F9E89", "#35B779", "#6DCD59", "#B4DE2C", "#FDE725"]

BANNERS = [
    {
        "file": "images/101_1_intro_banner.png",
        "number": "101",
        "title": ["Introduction to Altair"],
        "tagline": "Meet the charting library that speaks AI's language.",
    },
    {
        "file": "images/102_1_best_practices_banner.png",
        "number": "102",
        "title": ["Data Visualization", "Best Practices"],
        "tagline": "10 rules, 20 charts, and zero 3D pie charts.",
    },
    {
        "file": "images/103_1_ai_prompting_banner.png",
        "number": "103",
        "title": ["Effective AI Prompting", "with Altair"],
        "tagline": "Vague prompts make vague charts. Let's fix that.",
    },
    {
        "file": "images/201_1_advanced_charts_banner.png",
        "number": "201",
        "title": ["Introduction to", "Advanced Charts"],
        "tagline": "Charts that earn street cred and still tell the truth.",
    },
    {
        "file": "images/202_1_color_banner.png",
        "number": "202",
        "title": ["Using Color", "Intentionally"],
        "tagline": "Color is a spotlight, not confetti.",
    },
]

WIDTH, HEIGHT = 1600, 440

for banner in BANNERS:
    # The bar chart doodle on the right: 10 bars in viridis that climb up.
    heights = [70, 105, 90, 140, 125, 175, 160, 215, 200, 250]
    bars = ""
    dots = ""
    points = []
    for i, h in enumerate(heights):
        x = 1070 + i * 46
        y = 370 - h
        bars += f'<rect x="{x}" y="{y}" width="32" height="{h}" rx="5" fill="{VIRIDIS[i]}"/>'
        points.append(f"{x + 16},{y - 22}")
        dots += f'<circle cx="{x + 16}" cy="{y - 22}" r="5" fill="#FFFFFF"/>'
    line = f'<polyline points="{" ".join(points)}" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-opacity="0.85"/>'

    # The title can be one or two lines.
    title_svg = ""
    for i, text in enumerate(banner["title"]):
        title_svg += f'<text x="80" y="{232 + i * 74}" font-family="{FONT}" font-size="66" font-weight="700" fill="#FFFFFF">{text}</text>'
    tagline_y = 232 + (len(banner["title"]) - 1) * 74 + 64

    stops = "".join(
        f'<stop offset="{i / 9:.2f}" stop-color="{c}"/>' for i, c in enumerate(VIRIDIS)
    )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0E0B24"/>
      <stop offset="1" stop-color="#1D1A43"/>
    </linearGradient>
    <linearGradient id="stripe" x1="0" y1="0" x2="1" y2="0">{stops}</linearGradient>
  </defs>
  <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#bg)"/>
  <rect x="0" y="{HEIGHT - 14}" width="{WIDTH}" height="14" fill="url(#stripe)"/>

  <text x="80" y="80" font-family="{FONT}" font-size="24" font-weight="600" letter-spacing="5" fill="#B4DE2C">DATA VIZ WITH AI + VEGA-ALTAIR</text>
  <rect x="80" y="104" width="196" height="44" rx="22" fill="#35B779"/>
  <text x="178" y="134" text-anchor="middle" font-family="{FONT}" font-size="22" font-weight="700" fill="#0E0B24">NOTEBOOK {banner["number"]}</text>
  {title_svg}
  <text x="80" y="{tagline_y}" font-family="{FONT}" font-size="30" fill="#C8C6E6">{banner["tagline"]}</text>

  <line x1="1050" y1="370" x2="1540" y2="370" stroke="#FFFFFF" stroke-opacity="0.35" stroke-width="2"/>
  {bars}
  {line}
  {dots}
</svg>"""

    with open(banner["file"], "wb") as f:
        f.write(vlc.svg_to_png(svg, scale=1))
    print("saved", banner["file"])
