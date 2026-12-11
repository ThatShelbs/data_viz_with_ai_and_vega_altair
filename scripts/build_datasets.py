# Rebuilds every file in datasets/ as both .csv and .parquet.
# Run from the repo root:  uv run python scripts/build_datasets.py
#
# Sources
#   vega_datasets package ........ seattle_weather, gapminder, movies, stocks, cars,
#                                  barley, disasters, iowa_electricity (BSD-3 package,
#                                  original sources listed at github.com/vega/vega-datasets)
#   vega-datasets GitHub ......... penguins (Palmer Station LTER, CC0)
#   FiveThirtyEight GitHub ....... candy (CC BY 4.0)
#   Synthetic (made up here) ..... coffee_shop
#   Hand-typed snapshot .......... python_viz_libraries (GitHub stars + pypistats.org downloads)

import numpy as np
import pandas as pd
from vega_datasets import data

OUT = "datasets/"


def save(df, name):
    df.to_csv(OUT + name + ".csv", index=False)
    df.to_parquet(OUT + name + ".parquet", index=False)
    print(f"{name:<18} {len(df):>5} rows  {list(df.columns)}")


# --- Seattle weather: 4 years of daily weather ------------------------------
save(data.seattle_weather(), "seattle_weather")

# --- Gapminder: life expectancy, fertility and population by country ---------
gap = data.gapminder()
# The cluster number is a world region. Give it a human name.
regions = {
    0: "South Asia",
    1: "Europe & Central Asia",
    2: "Sub-Saharan Africa",
    3: "Americas",
    4: "East Asia & Pacific",
    5: "Middle East & North Africa",
}
gap["region"] = gap["cluster"].map(regions)
save(gap.drop(columns="cluster"), "gapminder")

# --- Movies: box office and ratings for ~3,000 films -------------------------
movies = data.movies()
movies.columns = [c.lower() for c in movies.columns]
# Some titles are numbers (like the movie "1776"). Keep every title as text.
movies["title"] = movies["title"].astype(str)
movies["release_date"] = pd.to_datetime(movies["release_date"], format="mixed", errors="coerce")
movies["release_year"] = movies["release_date"].dt.year
# A few release dates are typos from the future (2040+). Drop them.
movies = movies[movies["release_year"] <= 2010]
save(movies, "movies")

# --- Stocks: monthly prices for 5 tech companies, 2000 to 2010 ---------------
save(data.stocks(), "stocks")

# --- Cars: 1970s and early 80s cars ------------------------------------------
cars = data.cars()
cars.columns = [c.lower() for c in cars.columns]
save(cars, "cars")

# --- Barley: the famous Minnesota barley yields ------------------------------
save(data.barley(), "barley")

# --- Disasters: deaths from natural disasters since 1900 ---------------------
disasters = data.disasters()
disasters.columns = [c.lower() for c in disasters.columns]
save(disasters, "disasters")

# --- Iowa electricity: where Iowa's power came from, 2001 to 2017 ------------
save(data.iowa_electricity(), "iowa_electricity")

# --- Palmer penguins: 344 penguins from 3 islands in Antarctica --------------
penguins = pd.read_json(
    "https://raw.githubusercontent.com/vega/vega-datasets/main/data/penguins.json"
)
penguins.columns = [
    c.lower().replace(" (mm)", "_mm").replace(" (g)", "_g").replace(" ", "_")
    for c in penguins.columns
]
save(penguins, "penguins")

# --- FiveThirtyEight candy power ranking: 85 candies, 269,000 matchups -------
candy = pd.read_csv(
    "https://raw.githubusercontent.com/fivethirtyeight/data/master/candy-power-ranking/candy-data.csv",
    encoding="latin-1",
)
candy["competitorname"] = candy["competitorname"].str.replace("Õ", "'")
candy = candy.rename(columns={"competitorname": "candy"})
save(candy, "candy")

# --- Bean There, Done That: a made-up coffee shop's 2025 sales ---------------
# Synthetic on purpose: it has clean, believable patterns (weekends, seasons)
# so color and chart lessons are easy to see.
rng = np.random.default_rng(42)
days = pd.date_range("2025-01-01", "2025-12-31", freq="D")
drinks = {
    # drink: (price, average cups per day)
    "Drip Coffee": (3.00, 90),
    "Latte": (5.25, 70),
    "Cold Brew": (4.75, 35),
    "Cappuccino": (4.75, 30),
    "Pumpkin Spice Latte": (6.50, 0),
    "Hot Chocolate": (4.00, 15),
}
rows = []
for day in days:
    weekend_boost = 1.35 if day.day_of_week >= 5 else 1.0
    # Warmth goes from 0 in mid January to 1 in mid July.
    warmth = (1 - np.cos(2 * np.pi * (day.day_of_year - 15) / 365)) / 2
    for drink, (price, base) in drinks.items():
        mean = base
        if drink == "Cold Brew":
            mean = base * (0.3 + 2.0 * warmth)
        if drink == "Hot Chocolate":
            mean = base * (2.2 - 2.0 * warmth)
        if drink == "Pumpkin Spice Latte":
            # The PSL arrives in late August and is gone after November.
            mean = 55 if pd.Timestamp("2025-08-26") <= day <= pd.Timestamp("2025-11-30") else 0
        cups = int(rng.poisson(mean * weekend_boost))
        rows.append(
            {
                "date": day,
                "weekday": day.day_name(),
                "month": day.month_name(),
                "drink": drink,
                "cups": cups,
                "price": price,
                "revenue": round(cups * price, 2),
            }
        )
save(pd.DataFrame(rows), "coffee_shop")

# --- Python plotting libraries: a popularity snapshot ------------------------
# Typed in by hand on 2026-12-11 from:
#   GitHub stars ......... api.github.com/repos/<owner>/<repo>
#   Downloads last month . pypistats.org/api/packages/<name>/recent
#   First release ........ first upload of a 1.0-style release on pypi.org (Altair 1.0.0 = 2016-07-11)
libraries = pd.DataFrame(
    {
        "library": ["matplotlib", "plotly", "altair", "seaborn", "bokeh"],
        "github_stars": [23629, 18978, 10535, 14145, 20509],
        "downloads_last_month": [213311993, 63793819, 42340384, 31180908, 5596849],
        "repo_created": ["2011-02-19", "2013-11-21", "2015-09-19", "2012-06-18", "2012-03-26"],
        "as_of": "2026-12-11",
    }
)
save(libraries, "python_viz_libraries")
