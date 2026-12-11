# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project Purpose

This is an AI-first Python course for Vega-Altair.
We understand now that people want to learn and read code less than ever.
This course works for Python programmers and AI vibe coders alike.
By taking this course you will be better at data visualization even if you are just a viber and don't know Python.
It is accessible to anyone, even with zero Python coding experience (reading the code blocks is optional!).
A person will walk away with important skills for an AI coding future:
	- better data visualization skills and mental models
	- understanding and awareness of Altair
	- knowing whether they want to use Altair in their solution


## Project Methodology
- The .ipynb notebook is the core interface where people learn
- We use markdown for the course writing, fenced ```text code blocks for AI prompts (GitHub's notebook preview deletes `<textarea>` boxes, so never use them), and Python code blocks for code
- We use uv to manage the Python environment
- Every data visualization is saved as an image file in `images/` so it is viewable in both the .ipynb notebooks and the .html portables
- We generate an opening banner for each notebook that is consistent, professional, engaging, and clean, and that includes the actual notebook name
- We generate other illustrative diagrams, flow charts, and concept diagrams to supplement the text beyond the actual data visualizations
- The course is a GitHub repo, but we include links to a Colab version so people can run it in Colab
- The 300 level is not built yet. We will build it later because it will be paywalled and not included in the public repo

## Project Rules
- For data visualization, we go above and beyond to make compelling and professional visualizations that follow data visualization best practices
	- We prefer viridis and inferno as continuous and discrete color palettes
	- Use color with purpose
	- Legends with too many colors are not good
	- Sort with intention
	- Know when to make the insight easy to decode vs when to show off with visual flair
	- We avoid situations where labels collide or are tilted at 45 degrees
	- We ensure accuracy and validate our work
	- We know design principles like the data-ink ratio and the power of trellis charts, or small multiples
	- We are aware of fundamental and advanced charts
	- We put in a lot of extra work to move beyond a default chart to a thoughtful and powerful chart
	- We don't create misleading charts with axis manipulation or other data pitfalls
- We store files and keep the repository very orderly and intuitive so humans can easily onboard and work on this project
- We write the simplest and easiest to read code possible
	- We avoid parameterization, object-oriented programming, and functions unless they are a best practice and highly relevant
	- We avoid over-engineered code and overly defensive code that isn't necessary for the content
	- We write simple, easy to understand code with clear and concise comments
- We write plain and engaging prose in markdown explaining the core concepts
	- If something can be said in fewer words with the same impact, do it
	- We avoid AI tells and AI slop writing, such as em dashes, overly symmetric statements, and stuff of that sort
- We prove everything works before ending the objective
- We work in a few timely jokes and some humor every now and then. Learning should be fun
- We prefer interesting datasets that are fun to analyze
- Parking lot test: would a 6th grader or an 80 year old understand this course even if I printed it out on paper and left it in the Walmart parking lot?
- We search the web and use research, blogs, public knowledge, social media, and books to:
	- provide evidence and support our claims with facts and statistics
	- provide high quality supplemental sources and courses for continued learning or deeper reading
	- bring in additional points of view or potential concepts to teach
- We love lists of 3, 5, 10, and 15

## Repository Layout

This is a rough outline of what I would expect.

- `README.md` - course overview, course map with Colab links, and quick start.
- `datasets` - package imported, synthetic, and simply added datasets are saved as .csv and .parquet here.
- `images` - course banners, assets, and data visualizations are all saved here and named with the notebook they belong to and their order, e.g. 101_1_intro_banner.png is the very first image used in the first notebook.
- `portables` - each notebook is also exported as a .html version and saved here.
- `scripts` - small helper scripts that rebuild the datasets, banners, and diagrams.
- `start_jupyter.bat` and `start_jupyter.command` - double-click launchers (Windows, and Mac/Linux) that install uv if needed, run `uv sync`, and open JupyterLab in the repo folder. The Windows one also makes a `Start Jupyter.lnk` shortcut (gitignored) with the Jupyter logo from `images/jupyter_logo.ico`. Keep `.bat` files CRLF and `.command` files LF and executable (see `.gitattributes`).
- `101_introduction_to_altair.ipynb` - history of the package, popularity of the package, age of the package, comparison with other similar packages, what makes it unique, and 10 fundamental charts (bar chart, time series, etc.)
- `102_data_visualization_best_practices_with_altair.ipynb` - run through 10 best practices of data visualization and show a bad example and a good example of each rule in a chart
- `103_effective_ai_prompting_with_altair.ipynb` - given a dataset, run through prompt engineering best practices and show an ineffective prompt and an effective prompt for 10 different chart types
- `201_introduction_to_advanced_charts_with_altair.ipynb` - very advanced and unusual charts that ought to be used more because they improve upon a fundamental chart, or that simply create a lot of cred and visual flair for fun
- `202_using_color_intentionally_with_altair.ipynb` - a deep dive into one of the most important best practices of data visualization. Run through 10 examples of how to use color intentionally with before and after charts
- `301_building_an_altair_skill.ipynb` - don't build yet, but list as available soon on Gumroad | walks you through how to build your own simple, basic skill
- `302_using_altair_in_ds_ml.ipynb` - don't build yet, but list as available soon on Gumroad | 15 charts: 5 EDA charts, 5 classifier charts, 5 regression charts. Focus on charts that secure buy-in from the business rather than just simple AUC charts (although those are good too)
- `303_vibing_altair_into_web_apps.ipynb` - don't build yet, but list as available soon on Gumroad | explores how Altair can be integrated into a vibed React application
- `999_shelbs_altair_skill` - don't build yet, but list as available soon on Gumroad | a folder with a SKILL.md for an advanced skill you can plug and play
