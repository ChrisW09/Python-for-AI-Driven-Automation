# Module 2 — Data Science

> 🧭  [◀ Foundations](../01_foundations/)  ·  [🏠 Course home](../README.md)  ·  [Real-world I/O ▶](../03_real_world_io/)

> 🎓  **Lecture slides:** [Data Science with Python](../course_slides/module_02_data_science.pdf). They introduce the topic in class: one idea per slide, with the details in a linked appendix. The material below then goes deeper.

**Goal:** Master the library stack that powers every analytical Python codebase — pandas, NumPy, seaborn/matplotlib, statsmodels — plus the statistics you need to interpret what they show you.

**Estimated time:** 8–10 hours of focused study (core lessons 7–11; the optional appendices add ~10–11 hours more).

**Prerequisites:** Module 1 (functions, comprehensions).

> 🧭 **Where this fits.** Module 1 gave you Python; this module turns data into *insight* — the analytical half of every AI-automation project, and the groundwork for the I/O, machine-learning and AI-engineering modules that follow.

```
       pandas        ◄──►   NumPy           ◄──►  seaborn/matplotlib
   (NB 7 — tables)         (NB 8 — math)         (NB 9 — plots)
          │                       │                       │
          ▼ (optional)            │                       ▼ (optional)
    Data cleaning (A6)            │             Exploratory data analysis (A7)
                                  ▼
                              Statistics
                          (NB 10 — making
                           sense of the numbers)
                                  │
                                  ├──▶  (optional deep-dive)
                                  │     Regression analysis (A5)
                                  ▼
                            Time series
                          (NB 11 — forecasting)
                                  │
                                  ▼  (optional deep-dives)
                     Forecasting appendices A1 → A4
                  (ARIMA/ETS → Prophet & libraries →
                   deep learning → foundation models)

              At the end, or some weeks later: mixed review (A8)
```

## Notebooks at a glance

| # | Notebook | ⏱ Time | Difficulty | What you'll learn / build |
|---|---|---|---|---|
| 7 | `07_pandas_fundamentals.ipynb` | ~30–40 min | Beginner | DataFrames end to end — inspect, slice, filter, derive columns, `groupby`, plot — on an LLM API-call log, answering *"what is driving our API spend?"* |
| 8 | `08_numpy_fundamentals.ipynb` | ~35–50 min | Beginner / Intermediate | Arrays, boolean masks, broadcasting, axis aggregation — building to a vectorised latency A/B test of two LLM providers |
| 9 | `09_matplotlib_basics.ipynb` | ~35–50 min | Beginner | Charts in 1–3 lines with pandas `.plot()` + seaborn (`hue=`, `ax=`) — building to a 2×2 AI-ops executive dashboard |
| 10 | `10_statistics_basics.ipynb` | ~55–75 min | Beginner / Intermediate | Mean vs median, confidence intervals, t-tests, effect size, sample-size planning — one honest A/B test, unfolding |
| 11 | `11_time_series_forecasting.ipynb` | ~60–75 min | Intermediate | Resampling, rolling windows, decomposition, forecast baselines + Holt-Winters, walk-forward backtesting — a 90-day forecast you can defend |

## Optional appendices at a glance

The A-series is optional. It has three parts:

- **A1–A4** form a specialised forecasting sequence that deepens Notebook 11.
- **A5** deepens Notebook 10's statistics into full regression analysis.
- **A6–A8** are about everyday work with tables: clean a messy file, explore an unknown one, and check what you have learned.

A1–A5 are written in *reference style* — demos rather than fully scaffolded lessons. A6 and A7 are full lessons with checkpoints and exercises, and A8 is a collection of tasks. Every appendix runs end-to-end offline (A1–A4 via built-in stand-ins for optional libraries; A5–A8 need nothing beyond the bundled requirements).

> 💡 **Which one first?** If you want to work with your own files, do A6 right after Notebook 7. The tables in the lessons are tidy, and files from work often are not. A7 fits after Notebook 9, and A8 at the end of the module.

| Appendix | Notebook | ⏱ Time | Focus |
|---|---|---|---|
| A1 | `A1_forecasting_classical.ipynb` | ~75–90 min | ARIMA / SARIMA / ETS deep dive — stationarity, ACF/PACF, residual diagnostics, rolling-origin CV |
| A2 | `A2_forecasting_prophet_libraries.ipynb` | ~60–75 min | Prophet, NeuralProphet, sktime, Darts, Nixtla — when to reach for which |
| A3 | `A3_forecasting_deep_learning.ipynb` | ~75–90 min | LSTM + Transformer forecasters in PyTorch, from scratch |
| A4 | `A4_forecasting_foundation_models.ipynb` | ~45–60 min | TimesFM, Chronos, TabPFN-TS — zero-shot pretrained forecasters |
| A5 | `A5_regression_analysis.ipynb` | ~60–75 min | Simple → multiple OLS regression with statsmodels — confounding, diagnostics, robust errors, prediction intervals (pairs with NB 10) |
| A6 | `A6_data_cleaning.ipynb` | ~75–90 min | Clean a messy ticket export — labels, numbers and dates stored as text, codes, duplicates, gaps, joins — and put all steps into one function with a log (pairs with NB 7) |
| A7 | `A7_exploratory_data_analysis.ipynb` | ~75–90 min | Explore an unknown table in seven steps, with 731 real days of a bike-sharing service — and write one page about it (pairs with NB 9) |
| A8 | `A8_mixed_review_data.ipynb` | ~2 h | Mixed review: 22 tasks from the whole module. Nobody tells you which tool you need, and at the end you get a list of the sections to repeat |

## Notebook guides

### 07 · Pandas Fundamentals: Your First Real DataFrame — `07_pandas_fundamentals.ipynb`

You can do real data work with the lists and dicts from Module 1 — but past a handful of rows it hurts: no column labels, a hand-written loop for every filter. What you want is a **proper table you can program**, and that is pandas. One running dataset carries the whole notebook — a log of LLM API calls (model, token usage, cost, latency, customer segment) — and one business question keeps getting asked: *"What is actually driving our API spend?"* Each new pandas tool is introduced as the next move in answering it: build the table, inspect it, slice it, filter to the expensive calls, derive a cost column, group by model, then plot the answer.

The mental model to keep: a DataFrame is a **spreadsheet you can program** — rows are records, columns are `Series`, and every operation hands back a new table or column you can keep working on. Two "🔬 What actually happens" interludes demystify `.loc` vs `.iloc` and boolean masks, and a ⚠️ pitfall box covers chained indexing and the `ChainedAssignmentError`.

**Learning objectives:**
- Build a `DataFrame` from a dict and from a CSV.
- Inspect a new dataset with the standard "first five commands".
- Select columns and rows (`.loc` vs `.iloc`).
- Filter rows with **boolean masks** — the pandas idiom.
- Add derived columns from formulas and compute aggregates by category with `groupby`.
- Draw a first plot directly from a DataFrame.

**Sections:** 1 The pandas mental model · 2 Creating a DataFrame from a dict · 3 Inspecting a DataFrame · 4 Selecting columns · 5 Selecting rows — `loc` vs `iloc` · 6 Filtering — the boolean-mask idiom · 7 Adding and modifying columns · 8 Summary statistics & `value_counts` · 9 `groupby` — the most useful pandas verb · 10 Reading and writing CSV files · 11 A first plot — `df.plot()` · 12 The pandas patterns you'll see everywhere

**Practice:** 4 ✋ quick-exercise checkpoints · 5 🧪 practice exercises (⭐–⭐⭐, incl. a "Debug me 🐞") · 4 🧠 stretch exercises (⭐⭐⭐: growth rates, pivot tables, IQR outlier detection) · 🎁 mini-project: *A one-page report on `api_log.csv`*.

**Files/datasets:** The lesson body is self-contained (the demo CSV is embedded via `StringIO`); the 🎁 mini-project loads the repository's `../data/api_log.csv` (50 LLM API calls) from disk and saves an enriched copy back out.

### 08 · NumPy Fundamentals: Vectorised Math for AI Workloads — `08_numpy_fundamentals.ipynb`

NumPy is the bedrock of the Python data-science ecosystem — pandas, scikit-learn, TensorFlow and PyTorch all build on NumPy arrays or exchange data with them directly. For AI work specifically, *everything* (token counts, costs, latencies, probabilities, embeddings, model weights) eventually lives in an array. The running example is the **latencies of our LLM API calls**: first a few raw call times, then a matrix of 3 models × 4 latency stats, building up to an end-of-notebook A/B test of two providers.

The one mental model behind all of it: an array is **one flat, typed block of memory**, not a Python list of boxed objects — the speed, slices-as-views behaviour, broadcasting, and `dtype` surprises all follow from that single fact. "🔬 What actually happens" deep-dives cover why `arr * 2` beats a Python loop and walk the broadcasting algorithm step by step.

**Learning objectives:**
- Create and inspect NumPy arrays (`shape`, `dtype`, `ndim`).
- Index and slice 1-D and 2-D arrays, including with **boolean masks**.
- Perform **vectorised arithmetic** and use **ufuncs**.
- Understand **broadcasting** — how arrays of different shapes combine.
- Aggregate **along an axis** (`axis=0` vs `axis=1`); reshape, stack, and split arrays.
- Generate **reproducible** random data with `default_rng` and apply it all to a cost-and-latency analysis.

**Sections:** 1 Why NumPy? · 2 Creating arrays · 3 Inspecting an array — meet the running dataset · 4 Indexing and slicing · 5 Vectorised arithmetic · 6 Broadcasting · 7 Aggregations along an axis · 8 Reshape, stack, split · 9 Random data — reproducibly · 10 Putting it all together — the latency A/B test

**Practice:** 3 ✋ quick-exercise checkpoints · 5 🧪 practice exercises (⭐–⭐⭐, incl. a "Debug me 🐞") · 4 🧠 stretch exercises (⭐⭐⭐: 3σ outliers, law of large numbers, rolling mean, pairwise distances via broadcasting) · 🎁 mini-project: *Simulate an A/B test of two models*.

**Files/datasets:** None — fully self-contained synthetic data.

### 09 · Visualization Basics: Great Charts in a Few Lines — `09_matplotlib_basics.ipynb`

A plot answers questions that tables cannot — and you do **not** need twenty lines of matplotlib boilerplate to get one. Modern Python gives excellent charts in 1–3 lines: pandas `.plot()` straight from the DataFrame, seaborn for statistical charts with smart defaults, and matplotlib as the engine underneath, called directly only for final tweaks. One realistic DataFrame carries the whole notebook — **500 LLM support calls** (model, channel, tokens, cost, latency, satisfaction) — and each chart type answers a new question about the same calls, building toward one deliverable: the **2×2 executive dashboard** that returns in the capstone.

The workflow to internalise: **question → one-liner → `hue=`/`ax=`** — match the chart type to the question (trend → line, categories → bar, distribution → histogram/box, relationship → scatter, matrix → heatmap), draw it in one line, then split by category or compose panels with a single argument. A closing showcase reruns the whole toolkit on a real dataset, Palmer Penguins.

**Learning objectives:**
- Draw **line, bar, scatter, histogram, and box plots in 1–3 lines** of code.
- Plot directly from a DataFrame or Series with **`.plot()`**.
- Split any chart by category with seaborn's **`hue=`** — one argument instead of a loop.
- Build a **correlation heatmap** and a **pairplot** as one-liners.
- Compose a **2×2 dashboard** by passing `ax=` to pandas/seaborn.
- Add just enough polish (title, labels, size) and **save figures to PNG**.

**Sections:** 1 Setup — three imports and one style line · 2 The dataset — 500 LLM support calls · 3 Line plots · 4 Bar charts · 5 Histograms · 6 Scatter plots · 7 Box plots · 8 Heatmaps · 9 Many charts at once (pairplot + 2×2 dashboard) · 10 Polish & saving · 11 Which tool when — and the classic pitfalls · 📊 The same toolkit on a real dataset — Palmer Penguins

**Practice:** 3 ✋ quick-exercise checkpoints · 5 🧪 practice exercises (⭐–⭐⭐, incl. a "Refactor me 🐞") · 4 🧠 stretch exercises (⭐⭐⭐: the everything-plot, small multiples, stacked shared-axis panels, grouped box plots) · 🎁 mini-project: *Build a 2×2 AI-ops dashboard*.

**Files/datasets:** `../data/penguins.csv` for the Palmer Penguins showcase (if the file isn't found, seaborn downloads a copy); the 500-call dataset is generated in-notebook.

### 10 · Statistics That Pay for Themselves — `10_statistics_basics.ipynb`

Most data work needs very little formal statistics — but the bit you *do* need pays for itself within a week. Every section serves one concrete decision: *"We measured **Model A** (fast) against **Model B** (slow). Should we tell the team B is worse — and how confident can we be?"* The same two simulated latency datasets are carried from §2 to §8: first describe them honestly (mean vs median), then ask *is the gap real?* (CI, t-test), *is it big?* (effect size), and *did we even have enough data to ask?* (sample size). The whole notebook is one A/B test, unfolding — no theorem-proving, just careful use on the kind of data this course generates.

The tying mental model is the **sampling distribution**: your dataset is one draw from a machine that would spit out a slightly different sample every time, so the sample mean is a random variable with its own spread (`SE = σ/√n`). Confidence intervals, t-tests, p-values and power are bookkeeping on top of that one picture — the notebook even simulates the null hypothesis to show what a p-value actually is.

**Learning objectives:**
- Pick the right summary statistic (mean / median / robust stats) for a distribution.
- Read a **histogram + box plot** and explain distribution shape and tails.
- Compute a **confidence interval** for a mean by hand and with a library.
- Run a **t-test** (two-sample, two-sided) and *correctly* interpret its p-value.
- Compute an **effect size** (Cohen's *d*) and calculate the **sample size** needed to detect a chosen effect.
- Recognise the three classical statistical mistakes that ruin AI A/B tests in production.

**Sections:** 1 Setup · 2 Two latency datasets — see them before you summarise them · 3 Mean vs median — when each one lies · 4 Confidence intervals · 5 The t-test — is the difference *real*? · 6 Effect size — the number managers care about · 7 Sample size — how much data do I need? · 8 A complete A/B-test report · 9 The three classical mistakes (and the fixes)

**Practice:** 4 ✋ quick-exercise checkpoints · 4 🧪 practice exercises (⭐–⭐⭐, incl. a "Debug me 🐞") · 4 🧠 stretch exercises (⭐⭐⭐: paired t-test, bootstrap CI, permutation test, t-test from summary stats) · 🎁 mini-project: *Power analysis dashboard*.

**Files/datasets:** None — simulated latency batches generated in-notebook.

### 11 · Time Series and Forecasting Basics — `11_time_series_forecasting.ipynb`

Most of the data a business runs on is **time-shaped** — revenue per day, tickets per hour, signups per week — yet the course has so far treated rows as exchangeable. This notebook fixes that. Everything works on **two years of one daily metric**: the support bot's *automation rate* (the share of conversations it resolves without a human), aimed at one deliverable — *"forecast that rate for the next 90 days, and prove the forecast is trustworthy."* First tame the noise (resample, roll), then expose the structure (diff, decompose), then predict (baselines → Holt-Winters), and finally test honestly (walk-forward backtest).

Two mental models to carry: **(1) a time series = trend + seasonality + noise** — almost every technique here separates those three; **(2) you train on the past and test on the *future* — never shuffle**, because the moment you scramble time order, the future leaks into training and your error estimate becomes a lie. A closing ecosystem section shows the same forecast contract in statsmodels and previews sktime and Darts.

**Learning objectives:**
- Convert string dates to `datetime`, set a `DatetimeIndex`, and select date ranges.
- **Resample** from daily → weekly → monthly with the right aggregation per column.
- Compute **rolling means** and **expanding sums** for trend smoothing.
- **Decompose** a series into trend + seasonality + residual.
- Build four forecasts: **naive**, **seasonal-naive**, and **moving-average** baselines, plus **Holt-Winters** exponential smoothing.
- Evaluate honestly with **MAE/RMSE/MAPE** and **walk-forward backtesting** — and know which baseline to beat before declaring a model "good".

**Sections:** 1 The shape of a time series · 2 Setup — generate the series · 3 Selecting by date · 4 Resampling · 5 Rolling windows · 6 Date arithmetic — `.shift` and `.diff` · 7 Decomposition · 8 Forecasting — three baselines you must beat + Holt-Winters · 9 Visualising the forecasts · 10 Evaluating — MAE, RMSE, MAPE · 11 Walk-forward backtesting · 12 The full forecast — 90 days ahead · 13 The forecasting ecosystem

**Practice:** 4 ✋ quick-exercise checkpoints · 4 🧪 practice exercises (⭐–⭐⭐, incl. a "Debug me 🐞") · 4 🧠 stretch exercises (⭐⭐⭐: residual anomaly detection, two horizons, MAPE/sMAPE, walk-forward backtest) · 🎁 mini-project: *A weekly forecasting report*.

**Files/datasets:** None — the two-year daily series is generated in-notebook.

## Appendix guides

### A1 · Classical Forecasting: ARIMA / SARIMA / ETS — `A1_forecasting_classical.ipynb`

The deep dive behind Notebook 11's Holt-Winters: stationarity, the Box–Jenkins family (AR, MA, ARIMA, SARIMA) and the modern state-space ETS framework, all on a synthetic 18-month series of daily product searches with weekly seasonality, an upward trend, and a one-off promo bump. You'll diagnose stationarity with ADF + KPSS, watch "🔬 What actually happens" builds of differencing and the ACF by hand, read ACF/PACF plots to pick orders, fit `SARIMAX` with prediction intervals that survive a stakeholder review, check residual diagnostics, and compare models honestly with rolling-origin cross-validation — closing with a decision rubric for picking a classical model.

**Demos:** `statsmodels` (SARIMAX, ETS) — bundled with the course requirements, so this appendix runs fully offline with no extra installs. **Practice:** 4 ✋ checkpoints · 2 🧪 exercises (add a regressor via SARIMAX's "X"; auto-search the best `(p, d, q)`).

### A2 · Prophet & Modern Forecasting Libraries — `A2_forecasting_prophet_libraries.ipynb`

A guided tour of the modern forecasting ecosystem on the *same series as A1*, so results stay comparable: **Prophet** (Meta's additive decomposition with built-in holiday handling), **NeuralProphet** (its neural successor, without a release since 2024), **sktime** (scikit-learn-style API), **Darts** (one library, dozens of models) and the **Nixtla** speed-and-scale stack (`statsforecast` / `mlforecast` / `neuralforecast`) — ending in a decision rubric for which library to reach for when.

**Demos:** Prophet, NeuralProphet, sktime, Darts, Nixtla — real-library recipes are shown as ready-to-uncomment code, while the notebook runs offline via a **Prophet-style additive decomposition** stand-in (trend + seasonal + residual, recovered with statsmodels' `seasonal_decompose` from a series with known pieces), including a "🔬 What actually happens inside Prophet" walkthrough. **Practice:** 3 ✋ checkpoints · 2 🧪 exercises (add a holiday calendar to the hand-rolled decomposition; find where Prophet *under*-performs).

### A3 · Deep-Learning Forecasting (LSTM, Transformer) — `A3_forecasting_deep_learning.ipynb`

When you have lots of related series, rich covariates, or long horizons with strong non-linearities, deep-learning forecasters genuinely move the needle. This appendix implements two forecasters **from scratch in PyTorch** — an LSTM and a Transformer-encoder — on the same demand-flavoured series as A1/A2, with a careful "🔬 What actually happens" build of time-series windowing (`(n_samples, timesteps, n_features)`, one-step vs multi-step targets, windows built by hand). It closes with reference code for the production-grade alternatives: Darts (N-BEATS, N-HiTS, TFT) and `pytorch-forecasting`.

**Demos:** PyTorch (plus Darts / pytorch-forecasting as reference code). Runs offline: all torch cells are guarded by a `HAS_TORCH` flag, so without PyTorch installed the notebook still executes end-to-end and simply skips the training cells. **Practice:** 3 ✋ checkpoints · 2 🧪 exercises (train on multiple related series; probabilistic forecast via MC dropout).

### A4 · Forecasting Foundation Models (TimesFM, Chronos, TabPFN-TS) — `A4_forecasting_foundation_models.ipynb`

In 2024 forecasting had its *ChatGPT moment*: pretrained foundation models that **zero-shot a forecast** on a series they've never seen, often matching well-tuned classical models out of the box. This appendix surveys the three you'll hear about most — **Google TimesFM** (decoder-only patch transformer), **Amazon Chronos** (first a T5 that reads values as tokens, today a patch model) and **PriorLabs TabPFN-TS** — shows each API on the same demand series as A1–A3, and finishes with an honest discussion of when foundation models beat classical and when they don't.

**Demos:** `timesfm`, `chronos-forecasting`, `tabpfn-time-series` — each shown as ready-to-uncomment API recipes. Runs offline via §6's stand-in: three classical baselines and their average, which only holds the place of a foundation model, plus a tiny offline "history in, forecast out, no fitting" analogy. **Practice:** 3 ✋ checkpoints · 2 🧪 exercises (a "cold-start" sweep; a hybrid foundation-forecast + residual-GBM model).

### A5 · Regression Analysis: From Correlation to Explanation — `A5_regression_analysis.ipynb`

The statistics deep-dive behind Notebook 10, and the bridge to Module 5: **which factors actually drive a number, and by how much per unit?** The notebook simulates the monthly bills of 300 customers of an LLM API business from a *known* formula — so every regression result can be graded against ground truth. The arc: correlation flags the drivers but can't price or untangle them; a one-predictor fit gives a confidently *wrong* price (omitted-variable bias, demonstrated live); multiple regression with dummy variables recovers the planted coefficients and correctly zeroes a decoy predictor — but its naive CIs miss 3 of the 7 planted truths, because the noise is (deliberately) heteroscedastic. Residual diagnostics catch the funnel, robust **HC3 errors** repair the intervals — all 7 truths recovered — and the notebook closes with VIF, confidence vs prediction intervals, the statsmodels-vs-sklearn mindset split, and the five classical regression mistakes.

**Demos:** `statsmodels` (formula API, robust SEs, Breusch–Pagan) + `scikit-learn` — both bundled with the course requirements, so this appendix runs fully offline with no extra installs. **Practice:** 4 ✋ checkpoints · 3 🧪 exercises (subgroup refit; interaction terms; bootstrap CI for a coefficient) · 🎁 mini-project: a reusable `spend_driver_report()` with automatic heteroscedasticity handling.

### A6 · Data Cleaning: From a Messy Export to Numbers You Can Defend — `A6_data_cleaning.ipynb`

The tables in Notebook 7 were tidy. Here you get one month of support tickets as they come out of the company's tools. The team lead asks two questions: *Which channel makes customers wait longest?* and *Do we answer e-mails within the promised 24 hours?* pandas reads the raw file without a warning, and both answers are wrong. The lesson shows why, one problem at a time: ten spellings for three channels, a dot that turns the longest waiting times into the shortest, the code 9999, duplicates, and ratings that are missing most often where customers waited longest. After every step you ask *how many rows did I change, and which customers are in them?* At the end, one function does all steps, writes a log and stops at anything it does not know. Because the notebook makes the data itself, you can compare the result with the true values.

**Sections:** 1 The file · 2 Two answers, no warning · 3 Look before you repair: the audit · 4 One channel, many names · 5 Text that should be a number · 6 Dates · 7 Impossible, a code, or just extreme? · 8 Duplicates · 9 Missing values: first ask why · 10 Joining a second table · 11 One function, one log · 12 The same two questions again

**Practice:** 6 ✋ checkpoints · 4 🧪 exercises (⭐–⭐⭐⭐, incl. a "Debug me 🐞") · 4 🧠 stretch exercises (⭐⭐⭐: who is in the removed rows, the log as a table, a pattern that is only chance, the options of `read_csv`) · 🎁 mini-project: *clean an export of your own*. **Files:** none, the messy export is generated in the notebook.

### A7 · Exploratory Data Analysis: What a New Table Can Tell You — `A7_exploratory_data_analysis.ipynb`

You are new in the data team of a bike-sharing service in Washington. On your first day you get a table with 731 real days and one question: *What should we know before we plan the next year?* The lesson answers it in seven steps, from the source of the table to one page of sentences that hold. Before each look you say what you expect. If the data surprise you and your own calculation is right, four reasons are left: *the data are wrong, the documentation is wrong, the world was unusual, or your idea was too simple.* All four happen in this table. On the way you meet a correlation that misses a curve, Anscombe's four small tables, Simpson's paradox with penguins, and the reason why a surprising group is often only chance.

**Sections:** 1 The source — what is one row? · 2 The structure — which kind of column is it? · 3 The sense — can these values be true? · 4 One column — what is normal, what is extreme? · 5 Two columns — what goes together? · 6 Groups — is it the same everywhere? · 7 Write it down · 8 Steps 2 and 3 as a function

**Practice:** 6 ✋ checkpoints · 4 🧪 exercises (⭐–⭐⭐⭐, incl. a "Debug me 🐞") · 4 🧠 stretch exercises (⭐⭐⭐: two kinds of days in one number, the mild winter, a detector for unusual days, columns that say the same) · 🎁 mini-project: *one page about a table of your own*. **Files:** `../data/bike_sharing_daily.csv` and `../data/penguins.csv`, both real.

### A8 · Mixed Review: Tables, Charts and Statistics — `A8_mixed_review_data.ipynb`

The headings of the lessons tell you whether you need pandas, NumPy, a chart or a test. Here the 22 tasks are mixed, and deciding is a part of the task. Three of them also use A6 or A7 and are marked. Like the [review of Module 1](../01_foundations/A1_mixed_review_python.ipynb), this notebook teaches nothing new.

**Sections:** 1 What does it print? (8 tasks) · 2 Find the mistake 🐞 (4) · 3 Mixed tasks (6) · 4 A small case: does the assistant slow us down? (4 tasks that build on each other: find the problems in a table, repair them, compare two groups, and look again) · 5 Your plan

**How it works:** Every task has a collapsible solution with the real output and a short explanation. In Section 5 you enter the tasks that you did not solve, and a small program prints the sections to repeat. **Files:** none.

*Sources of A6–A8.* Topics and some ideas come from the Python course in [Advanced-Quantitative-Research-Methods](https://github.com/ChrisW09/Advanced-Quantitative-Research-Methods) (MIT licence, Copyright (c) 2024 Python Data Science Course). Data, code and text are new. The last cell of each notebook names what it takes from there.

## How these notebooks work

Every lesson opens with a metadata line (module · estimated time · difficulty) and a 🎯 objectives list, then teaches in short sections punctuated by **✋ Quick exercises (~2 min)** with collapsible solutions, "🔬 What actually happens" internals and 🔮 predict-the-output moments. Each core lesson ends with 🧪 practice exercises (⭐-rated, including a broken-code "Debug me 🐞"), 🧠 stretch exercises, a 🎁 bonus mini-project, key takeaways and a self-assessment. Everything runs **100% offline** — datasets are generated in-notebook or shipped in `../data/`. The A-series appendices are optional. A1–A5 are reference-style deep-dives: A1–A4 demo real forecasting libraries (Prophet, PyTorch, TimesFM, Chronos, …) via built-in stand-ins, with the real library installs optional (heavy deps are commented out at the bottom of `requirements.txt`); A5 deepens Notebook 10 into regression analysis using only bundled libraries. A6 and A7 are built like the core lessons, and A8 has only tasks and solutions.

*Diagrams.* The pictures of `loc` and `iloc`, `groupby`, the axes, the box plot and the choice of a chart (Notebooks 7–9) are drawn by `scripts/draw_diagrams.py`. Most of the ideas for them come from the same course as the topics of A6–A8.

## Where next

🔁 Do you want to check first what has stuck? The mixed review `A8_mixed_review_data.ipynb` takes about two hours.

→ **Module 3 — Real-world I/O** (`../03_real_world_io/12_apis_and_http.ipynb`)

---

📝 **Finished this module?** Test yourself with the [Module 2 quiz](../quizzes/quiz_02_data_science.ipynb) — five questions, ~12 minutes.
