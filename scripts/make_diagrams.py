# Draws the concept diagrams used in the notebooks and saves them to images/.
# Run from the repo root:  uv run python scripts/make_diagrams.py
#
# Same approach as make_banners.py: hand-written SVG, turned into PNG by vl-convert.

import vl_convert as vlc

FONT = "Segoe UI, Helvetica Neue, Arial, sans-serif"
MONO = "Cascadia Mono, Consolas, Menlo, monospace"
INK = "#1F2937"
MUTED = "#6B7280"
CARD = "#F5F4FA"
LINE = "#D9D6E8"
VIRIDIS = ["#440154", "#482878", "#3E4A89", "#31688E", "#26828E",
           "#1F9E89", "#35B779", "#6DCD59", "#B4DE2C", "#FDE725"]


def save(svg_body, width, height, path):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/>
    </marker>
  </defs>
  <rect width="{width}" height="{height}" fill="#FFFFFF"/>
  {svg_body}
</svg>"""
    with open(path, "wb") as f:
        f.write(vlc.svg_to_png(svg, scale=1))
    print("saved", path)


def title(text, subtitle=""):
    out = f'<text x="60" y="70" font-family="{FONT}" font-size="38" font-weight="700" fill="{INK}">{text}</text>'
    if subtitle:
        out += f'<text x="60" y="110" font-family="{FONT}" font-size="24" fill="{MUTED}">{subtitle}</text>'
    return out


def text_lines(x, y, lines, size=22, color=INK, font=FONT, weight="400", gap=1.4, anchor="start"):
    out = ""
    for i, line in enumerate(lines):
        line = line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        out += (f'<text x="{x}" y="{y + i * size * gap}" font-family="{font}" font-size="{size}" '
                f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}" xml:space="preserve">{line}</text>')
    return out


# ---------------------------------------------------------------------------
# 101: How Altair works
# ---------------------------------------------------------------------------
body = title("How Altair works", "You describe the chart in Python. Vega-Lite does the drawing.")
cards = [
    ("1. Your data", "A table, like a pandas DataFrame", VIRIDIS[1]),
    ("2. Altair code", "You say what you want", VIRIDIS[3]),
    ("3. Vega-Lite JSON", "Altair writes this for you", VIRIDIS[5]),
    ("4. Your chart", "Drawn in the browser or saved", VIRIDIS[7]),
]
for i, (name, note, color) in enumerate(cards):
    x = 60 + i * 385
    body += f'<rect x="{x}" y="150" width="330" height="300" rx="18" fill="{CARD}" stroke="{LINE}" stroke-width="2"/>'
    body += f'<rect x="{x}" y="150" width="330" height="12" rx="6" fill="{color}"/>'
    body += text_lines(x + 24, 205, [name], size=28, weight="700")
    body += text_lines(x + 24, 240, [note], size=19, color=MUTED)
    if i < 3:
        body += f'<line x1="{x + 338}" y1="300" x2="{x + 378}" y2="300" stroke="{MUTED}" stroke-width="4" marker-end="url(#arrow)"/>'
# Card contents
# 1. A tiny table
rows = [("drink", "cups"), ("Latte", "70"), ("Drip", "90"), ("Cold Brew", "35")]
for r, (a, b) in enumerate(rows):
    weight = "700" if r == 0 else "400"
    body += text_lines(84, 300 + r * 36, [a], size=20, font=MONO, weight=weight)
    body += text_lines(304, 300 + r * 36, [b], size=20, font=MONO, weight=weight, anchor="end")
    body += f'<line x1="84" y1="{310 + r * 36}" x2="306" y2="{310 + r * 36}" stroke="{LINE}" stroke-width="1.5"/>'
# 2. Altair code
body += text_lines(469, 300, ["alt.Chart(df)", "  .mark_bar()", "  .encode(", "    x=\"cups\",", "    y=\"drink\")"],
                   size=19, font=MONO, gap=1.45)
# 3. JSON
body += text_lines(854, 300, ['{"mark": "bar",', ' "encoding": {', '  "x": {"field": "cups"},', '  "y": {"field": "drink"}', ' }}'],
                   size=17, font=MONO, gap=1.6)
# 4. Mini chart
for r, (label, value) in enumerate([("Drip", 90), ("Latte", 70), ("Cold Brew", 35)]):
    y = 290 + r * 48
    body += text_lines(1335, y + 24, [label], size=17, color=MUTED, anchor="end")
    body += f'<rect x="1345" y="{y}" width="{value * 1.9}" height="34" rx="4" fill="{VIRIDIS[3]}"/>'
body += text_lines(60, 500, ["The trick: steps 3 and 4 happen for you. Your only job is step 2, and these days an AI can help you write it."],
                   size=22, color=MUTED)
save(body, 1600, 530, "images/101_3_how_altair_works.png")


# ---------------------------------------------------------------------------
# 101: Grammar of graphics
# ---------------------------------------------------------------------------
body = title("Every Altair chart has the same three ingredients",
             "Learn these three words and you can read (or ask AI for) almost any chart.")
parts = [
    ("Data", "What are we plotting?", ["alt.Chart(df)"], VIRIDIS[2]),
    ("Mark", "What shape draws it?", [".mark_bar()", ".mark_line()", ".mark_point()"], VIRIDIS[5]),
    ("Encoding", "Which column goes where?", [".encode(", "  x=..., y=...,", "  color=...)"], VIRIDIS[7]),
]
for i, (name, question, code, color) in enumerate(parts):
    x = 60 + i * 400
    body += f'<rect x="{x}" y="150" width="330" height="290" rx="18" fill="{CARD}" stroke="{color}" stroke-width="4"/>'
    body += text_lines(x + 165, 215, [name], size=40, weight="700", anchor="middle")
    body += text_lines(x + 165, 255, [question], size=21, color=MUTED, anchor="middle")
    body += text_lines(x + 40, 320, code, size=21, font=MONO, gap=1.5)
    sign = "+" if i < 2 else "="
    body += text_lines(x + 365, 312, [sign], size=56, weight="700", color=MUTED, anchor="middle")
# The resulting chart
body += f'<rect x="1260" y="150" width="290" height="290" rx="18" fill="#FFFFFF" stroke="{LINE}" stroke-width="2"/>'
body += text_lines(1405, 200, ["Chart"], size=34, weight="700", anchor="middle")
for b, h in enumerate([90, 140, 115, 190]):
    body += f'<rect x="{1300 + b * 55}" y="{410 - h}" width="40" height="{h}" rx="4" fill="{VIRIDIS[2 + b * 2]}"/>'
body += f'<line x1="1290" y1="410" x2="1520" y2="410" stroke="{MUTED}" stroke-width="2"/>'
save(body, 1600, 480, "images/101_5_grammar_of_graphics.png")


# ---------------------------------------------------------------------------
# 102: The 10 rules
# ---------------------------------------------------------------------------
body = title("The 10 rules in this notebook", "Each one gets a bad chart, a good chart, and a reason why.")
rules = [
    ("Start bars at zero", "Bar length is the message"),
    ("Sort with intention", "Biggest first, or in a natural order"),
    ("Cut the chart junk", "Every drop of ink should earn its keep"),
    ("Keep labels flat", "Nobody should tilt their head to read"),
    ("Use fewer colors", "More than about 5 and the legend wins"),
    ("Label directly", "Put names on the data, not in a legend"),
    ("Pick the right chart", "Compare with bars, not pie slices"),
    ("Use small multiples", "Untangle the spaghetti"),
    ("Show the full context", "Don't cherry-pick the time window"),
    ("Title the takeaway", "Tell readers what to see"),
]
for i, (rule, note) in enumerate(rules):
    col, row = i // 5, i % 5
    x = 60 + col * 760
    y = 145 + row * 112
    color = VIRIDIS[i]
    body += f'<rect x="{x}" y="{y}" width="720" height="92" rx="16" fill="{CARD}" stroke="{LINE}" stroke-width="2"/>'
    body += f'<circle cx="{x + 50}" cy="{y + 46}" r="30" fill="{color}"/>'
    number_color = "#FFFFFF" if i < 7 else INK
    body += text_lines(x + 50, y + 56, [str(i + 1)], size=28, weight="700", color=number_color, anchor="middle")
    body += text_lines(x + 100, y + 42, [rule], size=27, weight="700")
    body += text_lines(x + 100, y + 74, [note], size=20, color=MUTED)
save(body, 1600, 720, "images/102_2_ten_rules.png")


# ---------------------------------------------------------------------------
# 103: Anatomy of an effective chart prompt
# ---------------------------------------------------------------------------
body = title("Anatomy of an effective chart prompt",
             "Six parts. Skip one and the AI fills the gap with a guess.")
parts = [
    ("GOAL", "What question should the chart answer?", "Show which drinks peak in which season."),
    ("AUDIENCE", "Who reads it, and how fast?", "For the shop owner, glanced at on a phone."),
    ("DATA", "File, columns, types, units.", "datasets/coffee_shop.parquet: date, drink, cups."),
    ("CHART", "Type, x, y, color, sort.", "Line chart, weekly cups, one line per drink."),
    ("STYLE", "Palette, labels, title, size.", "Viridis, direct labels, no legend, flat labels."),
    ("CHECK", "How the AI should prove it works.", "Run it, save a PNG, and print weekly totals."),
]
for i, (tag, question, example) in enumerate(parts):
    y = 145 + i * 92
    color = VIRIDIS[[1, 3, 4, 5, 6, 7][i]]
    body += f'<rect x="60" y="{y}" width="1480" height="76" rx="14" fill="{CARD}" stroke="{LINE}" stroke-width="2"/>'
    body += f'<rect x="60" y="{y}" width="190" height="76" rx="14" fill="{color}"/>'
    tag_color = "#FFFFFF" if i < 5 else INK
    body += text_lines(155, y + 48, [tag], size=24, weight="700", color=tag_color, anchor="middle")
    body += text_lines(280, y + 47, [question], size=23, weight="600")
    body += text_lines(820, y + 47, [example], size=21, color=MUTED, font=FONT)
save(body, 1600, 720, "images/103_2_prompt_anatomy.png")


# ---------------------------------------------------------------------------
# 201: Upgrade paths from basic to advanced charts
# ---------------------------------------------------------------------------
body = title("Upgrade paths", "Every advanced chart in this notebook is a basic chart that leveled up.")
upgrades = [
    ("Bar chart", "Lollipop chart", "Same story, less ink"),
    ("Grouped bar chart", "Dumbbell chart", "Shows the gap, not just the two bars"),
    ("Line chart (2 dates)", "Slope chart", "Who went up, who went down"),
    ("Line chart (ranks)", "Bump chart", "Who's winning over time"),
    ("Histogram", "Ridgeline plot", "Many distributions in one glance"),
    ("Line chart (daily)", "Calendar heatmap", "Spot weekdays and seasons"),
    ("Pie chart", "Waffle chart", "Parts of a whole you can count"),
    ("Box plot", "Jittered strip plot", "See every data point"),
    ("Stacked area chart", "Streamgraph", "Rise and fall, with flair"),
    ("Scatter plot", "Linked brushing", "Select here, filter there"),
]
for i, (basic, fancy, why) in enumerate(upgrades):
    y = 140 + i * 62
    color = VIRIDIS[i]
    body += f'<rect x="60" y="{y}" width="360" height="50" rx="10" fill="{CARD}" stroke="{LINE}" stroke-width="2"/>'
    body += text_lines(240, y + 33, [basic], size=21, anchor="middle")
    body += f'<line x1="430" y1="{y + 25}" x2="520" y2="{y + 25}" stroke="{MUTED}" stroke-width="3" marker-end="url(#arrow)"/>'
    body += f'<rect x="530" y="{y}" width="360" height="50" rx="10" fill="{color}"/>'
    fancy_color = "#FFFFFF" if i < 7 else INK
    body += text_lines(710, y + 33, [fancy], size=21, weight="700", color=fancy_color, anchor="middle")
    body += text_lines(920, y + 33, [why], size=21, color=MUTED)
save(body, 1600, 780, "images/201_2_chart_upgrades.png")


# ---------------------------------------------------------------------------
# 202: The four kinds of color palettes
# ---------------------------------------------------------------------------
body = title("Four jobs color can do", "Pick the palette by the job, not by what looks pretty.")
inferno = ["#000004", "#1B0C41", "#4A0C6B", "#781C6D", "#A52C60",
           "#CF4446", "#ED6925", "#FB9B06", "#F7D13D", "#FCFFA4"]
diverging = ["#2166AC", "#4393C3", "#92C5DE", "#D1E5F0", "#F7F7F7",
             "#FDDBC7", "#F4A582", "#D6604D", "#B2182B"]
jobs = [
    ("Sequential", "Low to high", "Temperature, sales, counts", VIRIDIS),
    ("Diverging", "Below vs above a middle", "Profit vs loss, change vs average", diverging),
    ("Categorical", "Groups with no order", "Species, products, teams", ["#440154", "#3E4A89", "#26828E", "#35B779", "#B4DE2C"]),
    ("Highlight", "One thing vs everything else", "Your team, today, the outlier", ["#C8C8CF"] * 4 + ["#ED6925"] + ["#C8C8CF"] * 4),
]
for i, (name, job, examples, colors) in enumerate(jobs):
    y = 145 + i * 140
    body += f'<rect x="60" y="{y}" width="1480" height="118" rx="16" fill="{CARD}" stroke="{LINE}" stroke-width="2"/>'
    body += text_lines(95, y + 52, [name], size=30, weight="700")
    body += text_lines(95, y + 88, [job], size=21, color=MUTED)
    swatch_w = 560 / len(colors)
    for c, color in enumerate(colors):
        if name == "Categorical":
            body += f'<rect x="{430 + c * 112}" y="{y + 29}" width="96" height="60" rx="8" fill="{color}"/>'
        else:
            body += f'<rect x="{430 + c * swatch_w}" y="{y + 29}" width="{swatch_w + 0.5}" height="60" fill="{color}"/>'
    body += text_lines(1040, y + 52, ["Use for:"], size=19, color=MUTED, weight="600")
    body += text_lines(1040, y + 84, [examples], size=22)
save(body, 1600, 720, "images/202_2_palette_types.png")
