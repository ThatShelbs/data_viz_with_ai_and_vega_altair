# Data Viz with AI and Vega-Altair

**Make better charts, whether you write the Python yourself or ask an AI to write it for you.**

Nobody wants to read code anymore. AI writes most of it now. But AI still makes the same chart mistakes people do: rainbow legends, tilted labels, chopped axes and pie charts with eleven slices. The person who can spot those mistakes and ask for something better makes the better chart.

This course teaches you to be that person. It's built around [Vega-Altair](https://altair-viz.github.io/), a Python charting library with a clean, readable "grammar" that AI writes well.

**Who it's for:** Python programmers *and* AI vibe coders. You don't need to know any Python. Every lesson is explained in plain English, every chart is shown as a picture, and reading the code is optional.

**What you'll walk away with:**

1. Sharper data visualization skills and mental models (when to use which chart, and why)
2. A working understanding of Altair and what it's good at
3. Prompts that get AI to make good charts the first time
4. A clear answer to "should I use Altair for my project?"
5. A few new favorite chart types to show off

## Course map

Click a badge to run the notebook in Google Colab (free, nothing to install). Each notebook also has a self-contained HTML version in [`portables/`](portables/) that opens in any browser, even offline.

| # | Notebook | What you'll learn | Run it |
|---|---|---|---|
| 101 | [Introduction to Altair](101_introduction_to_altair.ipynb) | Where Altair came from, how popular it is, how it compares to matplotlib, seaborn, plotly and bokeh, and 10 fundamental charts. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_vega_altair/blob/main/101_introduction_to_altair.ipynb) |
| 102 | [Data Visualization Best Practices](102_data_visualization_best_practices_with_altair.ipynb) | 10 rules of good charts, each with a bad example and a fixed one. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_vega_altair/blob/main/102_data_visualization_best_practices_with_altair.ipynb) |
| 103 | [Effective AI Prompting](103_effective_ai_prompting_with_altair.ipynb) | 10 chart types, each with a vague prompt, an effective prompt, and the difference it makes. Plus a reusable prompt template. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_vega_altair/blob/main/103_effective_ai_prompting_with_altair.ipynb) |
| 201 | [Advanced Charts](201_introduction_to_advanced_charts_with_altair.ipynb) | 10 advanced charts that upgrade a basic one: lollipops, dumbbells, slopes, bumps, ridgelines, waffles, streamgraphs and interactive linked brushing. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_vega_altair/blob/main/201_introduction_to_advanced_charts_with_altair.ipynb) |
| 202 | [Using Color Intentionally](202_using_color_intentionally_with_altair.ipynb) | 10 before-and-after lessons on the most powerful (and most abused) tool in charting. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_vega_altair/blob/main/202_using_color_intentionally_with_altair.ipynb) |
| 301 | Building an Altair Skill | Build your own simple, reusable AI skill for making Altair charts. | Coming soon on Gumroad |
| 302 | Using Altair in Data Science and ML | 15 charts (5 EDA, 5 classifier, 5 regression) focused on winning buy-in from the business. | Coming soon on Gumroad |
| 303 | Vibing Altair into Web Apps | Bring Altair charts into a vibe-coded React application. | Coming soon on Gumroad |
| 999 | Shelb's Altair Skill | An advanced, plug-and-play skill for your AI coding assistant. | Coming soon on Gumroad |

Start at 101 if you're new. If you already know Altair, 102 and 202 are the ones that will change your charts the most.

## Quick start (on your own computer)

Download this repo (green **Code** button, then **Download ZIP**), unzip it, and double-click the launcher for your computer:

| Computer | Double-click this | |
|---|---|---|
| Windows | `start_jupyter.bat` | After the first run, a **Start Jupyter** shortcut with the Jupyter logo appears in the folder. Use that from then on, or drag it to your desktop. |
| Mac | `start_jupyter.command` | If your Mac says it can't be opened, right-click it, choose **Open**, then **Open** again. You only have to do this once. |
| Linux | Run `sh start_jupyter.command` in a terminal | |

The launcher does three things:

1. Installs [uv](https://docs.astral.sh/uv/), the tool that manages Python for this course, if you don't have it yet
2. Installs the exact packages the course needs into a private `.venv` folder (it won't touch anything else on your computer)
3. Opens JupyterLab in your browser, right in this folder

The first run takes a minute or two. After that it opens in a few seconds. Keep the black window open while you work and close it when you're done. Then open any notebook and run it top to bottom.

**Prefer typing commands?** From this folder, run:

```powershell
uv sync
```

```powershell
uv run jupyter lab
```

## What's in the repo

```
101_ ... 202_*.ipynb   the course notebooks (start here)
start_jupyter.bat      double-click on Windows to install everything and open Jupyter
start_jupyter.command  the same thing for Mac and Linux
portables/             each notebook as a single HTML file you can open anywhere
images/                banners, diagrams and every chart, named <notebook>_<order>_<name>.png
datasets/              every dataset as .csv and .parquet
scripts/               helper scripts that rebuild the datasets, banners and diagrams
pyproject.toml         the Python packages the course uses (uv reads this)
```

To rebuild the supporting files from scratch:

```powershell
uv run python scripts/build_datasets.py
```

```powershell
uv run python scripts/make_banners.py
```

```powershell
uv run python scripts/make_diagrams.py
```

To re-run a notebook and refresh its HTML portable:

```powershell
uv run jupyter nbconvert --to notebook --execute --inplace 101_introduction_to_altair.ipynb
```

```powershell
uv run jupyter nbconvert --to html --embed-images --output-dir portables 101_introduction_to_altair.ipynb
```

## Datasets and credits

| Dataset | What it is | Source |
|---|---|---|
| `candy` | 85 Halloween candies and how often each won a head-to-head matchup | [FiveThirtyEight](https://github.com/fivethirtyeight/data/tree/master/candy-power-ranking), CC BY 4.0 |
| `penguins` | Body measurements of 344 Antarctic penguins | [Palmer Penguins](https://allisonhorst.github.io/palmerpenguins/), Dr. Kristen Gorman and Palmer Station LTER, CC0 |
| `movies` | Budgets, box office and ratings for about 3,200 films | [vega-datasets](https://github.com/vega/vega-datasets) |
| `gapminder` | Life expectancy, fertility and population for 63 countries, 1955 to 2005 | [vega-datasets](https://github.com/vega/vega-datasets), originally [Gapminder](https://www.gapminder.org/) |
| `seattle_weather` | Daily Seattle weather, 2012 to 2015 | [vega-datasets](https://github.com/vega/vega-datasets), originally NOAA |
| `stocks` | Monthly share prices for 5 tech companies, 2000 to 2010 | [vega-datasets](https://github.com/vega/vega-datasets) |
| `cars` | Classic 1970s and 80s car specs | [vega-datasets](https://github.com/vega/vega-datasets), originally the UCI Machine Learning Repository |
| `barley` | The famous 1930s Minnesota barley yield trials | [vega-datasets](https://github.com/vega/vega-datasets) |
| `disasters` | Deaths from natural disasters by type and year | [vega-datasets](https://github.com/vega/vega-datasets), originally [Our World in Data](https://ourworldindata.org/natural-disasters) |
| `iowa_electricity` | Iowa's electricity generation by source, 2001 to 2017 | [vega-datasets](https://github.com/vega/vega-datasets), originally the U.S. EIA |
| `coffee_shop` | A year of daily sales at "Bean There, Done That," a coffee shop that doesn't exist | Synthetic, made by `scripts/build_datasets.py` |
| `python_viz_libraries` | GitHub stars and monthly downloads for popular Python chart libraries | GitHub and [pypistats.org](https://pypistats.org/), snapshot taken December 2026 |

## Where to keep learning

- [Vega-Altair documentation and gallery](https://altair-viz.github.io/)
- [UW Visualization Curriculum](https://uwdata.github.io/visualization-curriculum/), a free, deeper course built on Altair
- [Fundamentals of Data Visualization](https://clauswilke.com/dataviz/) by Claus O. Wilke, free online
- [Storytelling with Data](https://www.storytellingwithdata.com/) by Cole Nussbaumer Knaflic
- [The Datawrapper blog](https://blog.datawrapper.de/), especially its posts on color

Each notebook ends with its own reading list for that topic.

## License

The course notebooks, code and images are released under the [MIT License](LICENSE). The datasets keep their original licenses, listed in [Datasets and credits](#datasets-and-credits) (for example, the candy data is CC BY 4.0 from FiveThirtyEight).
