<p align="center">
  <img src="docs/images/hero.png" width="900"
       alt="Python for AI-Driven Automation &amp; Business Data Science — from your first line of Python to shipping AI in production, across Foundations, Data Science, Machine Learning, Deep Learning, AI Engineering, Agents &amp; MCP, and Production.">
</p>

<p align="center">
  From your first line of Python to shipping a real AI-driven automation —<br>
  a hands-on curriculum (self-paced <em>or</em> instructor-led) across Python fluency, business data science,<br>
  machine learning, deep learning, AI engineering, and production.
</p>

<p align="center">
  <img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-3da639.svg">
  <img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776ab.svg?logo=python&logoColor=white">
  <img alt="Jupyter" src="https://img.shields.io/badge/Jupyter-notebooks-f37726.svg?logo=jupyter&logoColor=white">
  <a href="#-open-any-notebook-in-colab"><img alt="Open in Colab" src="https://img.shields.io/badge/Open%20in-Colab-f9ab00.svg?logo=googlecolab&logoColor=white"></a>
  <img alt="Runs 100% offline" src="https://img.shields.io/badge/Runs-100%25%20offline-2ea44f.svg">
  <img alt="425 checkpoints, kernel-tested" src="https://img.shields.io/badge/425%20checkpoints-kernel--tested-8a2be2.svg">
  <a href="https://chrisw09.github.io/Python-for-AI-Driven-Automation/"><img alt="Documentation" src="https://img.shields.io/badge/Docs-online-0a507a.svg?logo=sphinx&logoColor=white"></a>
</p>

<p align="center">
  <b>144 runnable notebooks · 21 modules · 300+ end-of-lesson exercises · 425 in-lesson checkpoints · 100% offline</b>
</p>

<p align="center">
  <a href="#-quick-start">🚀 Quick start</a> &nbsp;·&nbsp;
  <a href="#-course-slides">🎓 Course slides</a> &nbsp;·&nbsp;
  <a href="#-curriculum">📚 Curriculum</a> &nbsp;·&nbsp;
  <a href="https://chrisw09.github.io/Python-for-AI-Driven-Automation/">📖 Documentation</a> &nbsp;·&nbsp;
  <a href="#-how-each-notebook-works">📓 How it works</a> &nbsp;·&nbsp;
  <a href="#-open-any-notebook-in-colab">▶️ Open in Colab</a> &nbsp;·&nbsp;
  <a href="#-contributing--licence">🤝 Contributing</a>
</p>

---

## Contents

- [Course slides](#-course-slides): the lecture decks, as PDF plus LaTeX source
- [Why this course](#-why-this-course)
- [What's new](#-whats-new)
- [Quick start](#-quick-start)
- [Choose your path](#-choose-your-path)
- [Curriculum](#-curriculum)
- [Repository layout](#-repository-layout)
- [Datasets](#-datasets)
- [How each notebook works](#-how-each-notebook-works)
- [LLM providers](#-llm-providers)
- [Open any notebook in Colab](#-open-any-notebook-in-colab) — one-click links to all 144 notebooks
- [Documentation site](#-documentation-site)
- [About](#-about)
- [Citation](#-citation)
- [Contributing &amp; licence](#-contributing--licence)

---

## 🎓 Course slides

These are the lecture decks for **AI-Driven Automation** (Bielefeld School of Business, HSBI). Each deck has two halves that are linked with each other:

- **Lecture part:** one idea per slide, large type, few details. This is what is shown in class.
- **Appendix:** the details in the same order (Part 1 = A, Part 2 = B, …): code, prompts, set-up steps, tables and sources. A small *Details* label on a lecture slide jumps to the matching appendix slide, and a *back* label returns. The last section holds a glossary and a self-test with answers.

The bookmarks of each PDF list every slide with its number, so a single slide is quick to find.

Each deck has a PDF and its LaTeX source. The source carries speaker notes for every slide, with the time it takes and questions for the room: uncomment `\def\WITHNOTES{}` at the top of the `.tex` to build the presenter version. All decks take their look from [`aida_style.sty`](./course_slides/aida_style.sty), so keep that file next to the `.tex` files, and compile three times so that the links and slide numbers are right. → [`course_slides/`](./course_slides/)

<table>
<tr>
<td width="50%" valign="top">

**1 · AI-Assisted Coding: From Idea to Working Prototype**<br>
VS Code, Git, GitHub Copilot and coding agents, then three POCs that build on each other: a Streamlit data app, a FastAPI + SQLite app with three layers, and an XGBoost churn model behind the API.

📄 [Slides](./course_slides/01_ai_assisted_coding.pdf) · 📝 [LaTeX](./course_slides/01_ai_assisted_coding.tex)

</td>
<td width="50%" valign="top">

**2 · LLMs, RAG &amp; Agentic AI**<br>
From next-token prediction to working agents: how LLMs work, using them well, risks, RAG with vector databases, agents, and the **harness**, the software that turns a model into an agent, with Claude Code (Anthropic), Codex (OpenAI) and Antigravity (Google) compared. It ends with three hands-on prototypes: a PDF chat, a semantic search, and a support agent.

📄 [Slides](./course_slides/02_llms_rag_agentic_ai.pdf) · 📝 [LaTeX](./course_slides/02_llms_rag_agentic_ai.tex)

</td>
</tr>
</table>

### One deck for every module

Each of the modules 1–20 also has a shorter deck of its own. It introduces the topic in class in about an hour: the question, the main ideas and the typical mistakes. Afterwards the students go deeper with the notebooks, and the last slides say where to start. The numbers on the slides come from the material of the module, so they can be found, checked and changed there.

<!-- module decks: start -->

| Module | Deck | It opens with | Files |
|---|---|---|---|
| [1](./01_foundations/) | **Python Foundations** | After one notebook, you understand every line of this report | [PDF](./course_slides/module_01_foundations.pdf) · [LaTeX](./course_slides/module_01_foundations.tex) |
| [2](./02_data_science/) | **Data Science with Python** | What is driving our AI bill? | [PDF](./course_slides/module_02_data_science.pdf) · [LaTeX](./course_slides/module_02_data_science.tex) |
| [3](./03_real_world_io/) | **Real-World Data: APIs and Databases** | What will the weather do this week in our four cities? | [PDF](./course_slides/module_03_real_world_io.pdf) · [LaTeX](./course_slides/module_03_real_world_io.tex) |
| [4](./04_webscraping/) | **Web Scraping** | The prices are on the website. Do we copy them by hand? | [PDF](./course_slides/module_04_webscraping.pdf) · [LaTeX](./course_slides/module_04_webscraping.tex) |
| [5](./05_machine_learning/) | **Machine Learning** | Which customer will leave us next? | [PDF](./course_slides/module_05_machine_learning.pdf) · [LaTeX](./course_slides/module_05_machine_learning.tex) |
| [6](./06_pytorch/) | **Deep Learning with PyTorch** | What happens when you press fit? | [PDF](./course_slides/module_06_pytorch.pdf) · [LaTeX](./course_slides/module_06_pytorch.tex) |
| [7](./07_industry_applications/) | **Machine Learning in Industry** | The model is right in 90% of the cases. So what? | [PDF](./course_slides/module_07_industry_applications.pdf) · [LaTeX](./course_slides/module_07_industry_applications.tex) |
| [8](./08_ai_engineering/) | **AI Engineering** | Helpa answers politely, fluently and wrongly | [PDF](./course_slides/module_08_ai_engineering.pdf) · [LaTeX](./course_slides/module_08_ai_engineering.tex) |
| [9](./09_building_ai_pocs/) | **Building AI Prototypes** | On Monday a question, on Wednesday an app | [PDF](./course_slides/module_09_building_ai_pocs.pdf) · [LaTeX](./course_slides/module_09_building_ai_pocs.tex) |
| [10](./10_agents_tools_mcp/) | **Agents, Tools and MCP** | One question, and no single look-up answers it | [PDF](./course_slides/module_10_agents_tools_mcp.pdf) · [LaTeX](./course_slides/module_10_agents_tools_mcp.tex) |
| [11](./11_nlp/) | **Language as Data: Topics and Sentiment** | 50,000 customers have written. Who reads it all? | [PDF](./course_slides/module_11_nlp.pdf) · [LaTeX](./course_slides/module_11_nlp.tex) |
| [12](./12_deeptab/) | **Deep Learning for Tables** | Does this table need a neural network? | [PDF](./course_slides/module_12_deeptab.pdf) · [LaTeX](./course_slides/module_12_deeptab.tex) |
| [13](./13_production/) | **From Notebook to Production** | The report works. But somebody has to click. | [PDF](./course_slides/module_13_production.pdf) · [LaTeX](./course_slides/module_13_production.tex) |
| [14](./14_cicd/) | **CI/CD and Deployment** | You change one word. Minutes later, everybody sees it. | [PDF](./course_slides/module_14_cicd.pdf) · [LaTeX](./course_slides/module_14_cicd.tex) |
| [15](./15_capstones/) | **Capstone Projects** | Two assignments on your desk | [PDF](./course_slides/module_15_capstones.pdf) · [LaTeX](./course_slides/module_15_capstones.tex) |
| [16](./16_business_ai/) | **AI in the Company** | Customers wait four and a half hours. Can AI help? | [PDF](./course_slides/module_16_business_ai.pdf) · [LaTeX](./course_slides/module_16_business_ai.tex) |
| [17](./17_django/) | **Web Apps with Django** | “Nice model. Where do I click?” | [PDF](./course_slides/module_17_django.pdf) · [LaTeX](./course_slides/module_17_django.tex) |
| [18](./18_compound_ai_evaluation/) | **Which Change Did It? Evaluating AI Systems** | The bot is better. Which of three changes did it? | [PDF](./course_slides/module_18_compound_ai_evaluation.pdf) · [LaTeX](./course_slides/module_18_compound_ai_evaluation.tex) |
| [19](./19_containers_docker/) | **Containers and Docker** | “It works on my machine” | [PDF](./course_slides/module_19_containers_docker.pdf) · [LaTeX](./course_slides/module_19_containers_docker.tex) |
| [20](./20_typed_decision_models/) | **Typed Decision Models** | Which team should handle this ticket? | [PDF](./course_slides/module_20_typed_decision_models.pdf) · [LaTeX](./course_slides/module_20_typed_decision_models.tex) |

<!-- module decks: end -->

`make -C course_slides` builds these decks, and `make -C course_slides notes` builds the presenter versions (slide on the left, speaker notes on the right).

---

## ⚡ Why this course

- **End to end.** From `print("hello")` to a deployed, scheduled AI automation — no gaps assumed, no steps skipped.
- **Runs anywhere.** One click into Google Colab, or `pip install` locally. Every notebook runs **100% offline** — no API key, no paid service required.
- **Learn by doing.** **300+ exercises** — including a deliberate 🐞 debug-me in most lessons — every one shipping with a worked solution and the *reasoning* behind it.
- **Built for live teaching.** Every lesson is punctuated with short ✋ **Quick exercise** checkpoints (~2 min each) at natural section breaks, so a class can alternate ~20 minutes of instruction with a quick hands-on pause. **425 across the course**, each with a scaffolded starter and a collapsible solution — and every solution has been **executed in a fresh kernel to confirm it runs**.
- **Modern, minimal code.** Charts in 1–3 lines (pandas `.plot()`, seaborn, sklearn's built-in plot helpers), pipelines over boilerplate — you learn the way practitioners actually write Python today.
- **Visual where it counts.** Key ideas — loops, slices, `groupby`, train/test splits, k-fold cross-validation, grid search, RAG pipelines, MCP topology — come with clean diagrams embedded right in the notebooks.
- **Real business problems.** Churn &amp; CLV, fraud detection, demand forecasting, customer segmentation, RAG assistants, and AI governance — not toy datasets.

---

## ✨ What's new

- **🧹 Data cleaning, data exploration and two mixed reviews.** Module 2 gains three appendices, and Module 1 gets its first one. *A6* starts with a ticket export that pandas reads without a warning and that gives two wrong answers. It repairs the file step by step and ends with one function that logs every decision. *A7* explores a table of 731 real days in seven steps, finds a mistake in the documentation of the data, and ends with one page of sentences that hold. The two reviews, *A1* of Module 1 and *A8* of Module 2, mix 22 tasks each without saying which tool you need, and end with a list of the sections to repeat. → [Module 2](./02_data_science/) and [Module 1](./01_foundations/)
- **🖼️ New diagrams in the first two modules.** Ten pictures in Notebooks 2–5 and 7–9 show ideas that only words explained before: `for` and `while`, `break` and `continue`, slices, the way through a nested dictionary, `loc` and `iloc`, `groupby`, axes, the parts of a box plot, and which chart answers which question. Seven of them are in the fast track as well. Notebook 5 now also explains the difference between `print` and `return`. → [Module 1](./01_foundations/) and [Module 2](./02_data_science/)
- **🎯 A new module on typed decision models.** Many programs ask an LLM for a decision and then search the paragraph for the answer. A *typed decision model* returns one probability for each allowed answer instead, and no text. You build a small one, derive the threshold for an action from the costs of a mistake, measure the calibration of eight real models, and test 15 judges for bias, all with the recorded answers of a study from October 2026. A guide covers the services of TypeSafe, OpenAI, Google, OpenRouter and Ollama. → [Module 20](./20_typed_decision_models/)
- **🧰 Agent harnesses.** Module 10 gains two appendices on the program that turns a model into an agent. *A1* builds a harness in plain Python: the loop, a fence around the tools, permissions, an `AGENTS.md` rules file, skills, compaction, helper agents, memory, hooks and the bill. *A2* is a guide to the products as of December 2026: Claude Code (Anthropic), Codex (OpenAI) and Antigravity (Google) side by side, then GitHub Copilot, Grok Build, OpenCode, Pi and others, the open standards, the evidence and the security incidents of the year. → [Module 10](./10_agents_tools_mcp/)
- **🎓 Course slides.** This adds two lecture decks with full speaker notes. *AI-Assisted Coding: From Idea to Working Prototype* covers VS Code, Copilot, and three POCs built with Streamlit, FastAPI, SQLite and XGBoost. *LLMs, RAG & Agentic AI* runs from next-token prediction to tool-using agents, explains the harness around them with the products of Anthropic, OpenAI and Google, and ends with three LLM prototypes. Each deck has a broad lecture part and a linked appendix with the details. → [Course slides](#-course-slides)
- **☕ A new module on Compound AI Evaluation.** *Which pipeline knob actually moved quality — and is the difference real?* Factorial designs over your system's factors, replication vs LLM noise, ANOVA attribution with effect sizes and interactions, cost/quality Pareto frontiers — built by hand, 100% offline, then expressed in a few lines of **[CAFE](https://github.com/fabian-lu/Cafe)** (Compound-AI Factorial Evaluation, [cafe-ai.de](https://cafe-ai.de)). → [Module 18](./18_compound_ai_evaluation/)
- **🔥 A new PyTorch module — deep learning as full lessons.** Tensors → autograd → the five-step training loop (NB 20); the training craft — the two-curve overfitting diagnostic, dropout & weight decay, early stopping, LR schedules, save/load, a live four-bug clinic (NB 21); then embeddings for categorical data, an honest bake-off vs gradient boosting, a sklearn-style wrapper and model export for serving (NB 22) — all on the course's own churn data, 100% offline (Colab ships PyTorch preinstalled). The Module 5 appendix mini-track (A1–A3) stays as the condensed reference tour. → [Module 6](./06_pytorch/)
- **🕸️ A new Web Scraping module.** BeautifulSoup fundamentals (`robots.txt`, politeness, pagination), managed scraping with **Firecrawl**, and the **OpenAlex** open scholarly API — the "check for an open API before you scrape" discipline, all runnable 100% offline. → [Module 4](./04_webscraping/)
- **🛠️ Hands-on labs for shipping.** [CI/CD & Deployment](./14_cicd/) (Docker, GitHub Actions, DNS/HTTPS — *simulated in pure Python*, no Docker required) and [Django](./17_django/) (a real ORM/views/forms/auth app booted inside a notebook) now ship runnable lab notebooks alongside their mini-books.
- **📦 A new Containers & Docker module.** What a container actually *is*: images &amp; layers, the overlay filesystem, namespaces &amp; cgroups, and Dockerfile patterns for Python/data-science/GPU workloads — a first-principles mini-book plus a 100% offline lab that rebuilds image layers, the build cache, and OverlayFS in pure Python. The fundamentals deep-dive behind Module 14. → [Module 19](./19_containers_docker/)
- **🏎️ The fast track now spans the whole course.** 22 trimmed notebooks (~26.5 h): the 14 core essentials plus **8 breadth extensions** mirroring the applied modules — forecasting, model evaluation, industry applications, NLP, deployment, a capstone, and web scraping. → [`fast_track/`](./fast_track/)
- **🧪 Module quizzes.** Eighteen short multiple-choice quizzes — one for nearly every module — to check what actually stuck. → [`quizzes/`](./quizzes/)
- **✋ Interactive in-lesson checkpoints, built for live teaching.** Every lesson embeds short ~2-minute *Quick exercise* checkpoints at natural section breaks — **425 across the course** — each with a scaffolded starter and a collapsible solution, **executed in a fresh kernel to confirm it runs**. The lecture → try → reveal rhythm turns any lesson into an interactive class with zero prep. → [How each notebook works](#-how-each-notebook-works)
- **🔌 100% offline, end to end.** Every notebook — including the LLM, RAG, agent, and scraping lessons — runs with no API key via a built-in `MockLLM` and offline stand-ins for the heavy libraries.

---

## 🚀 Quick start

A taste of the style you'll be writing by Module 5 — a full, leakage-free model in a handful of lines (pipelines over boilerplate, just like real practitioners):

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

# X, y: a feature matrix and churn labels you've already loaded (see Module 5)
churn_model = make_pipeline(StandardScaler(), LogisticRegression())
auc = cross_val_score(churn_model, X, y, cv=5, scoring="roc_auc").mean()
print(f"5-fold ROC-AUC: {auc:.3f}")
```

No setup yet — just open a notebook and press **Run**:

### ▶︎ Google Colab — zero setup *(recommended)*

Click a badge to open a notebook in your browser; nothing to install.

> 🔑 **You need a free Google account to *run* the notebooks.** Colab gives each signed-in user a free cloud runtime, so the first time you press **Run** it will ask you to sign in (any Gmail account works). Without signing in you can read a notebook but not execute its cells. No Google account? Use the **Local Jupyter** option below instead.

- **Start the full course** — `00_master_onboarding.ipynb` &nbsp; [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/00_onboarding/00_master_onboarding.ipynb)
- **Start the fast track** — `00_fast_track_onboarding.ipynb` &nbsp; [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/00_fast_track_onboarding.ipynb)
- **See it work first (5 min)** — `00c_see_it_work.ipynb` &nbsp; [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/00_onboarding/00c_see_it_work.ipynb)

Every notebook is listed with its own Colab link in [Open any notebook in Colab](#-open-any-notebook-in-colab).

### ⌥ Local Jupyter

```bash
python3 -m venv .venv             # Windows: py -m venv .venv
source .venv/bin/activate         # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Needs **Python 3.11 or newer** (last full run on 3.11). Module 0 includes an environment-check cell. The heavier optional libraries (PyTorch for Module 6 and the ML appendices, Prophet, FAISS, LangChain, …) stay commented-out at the bottom of `requirements.txt` — every notebook that uses one still runs offline via a built-in stand-in or a graceful skip, so install them only to see the real library at work. (Colab ships PyTorch preinstalled, so Module 6 needs no install there at all.)

---

## 🧭 Choose your path

| | 🎓 **Complete course** | 🏎️ **Fast track** |
|---|---|---|
| **Scope** | All 20 content modules + 36 optional appendices | The essentials, condensed |
| **Notebooks** | 54 lessons + 8 labs (+ 36 appendices) | 23 (onboarding + 22 lessons) |
| **Time** | ~129 hours | ~26.5 hours |
| **Best for** | Depth — every exercise, stretch problem &amp; capstone | A credible end-to-end pass in a few evenings |
| **Start here** | [`00_master_onboarding.ipynb`](./00_onboarding/00_master_onboarding.ipynb) | [`fast_track/`](./fast_track/) |

New here? [`00c_see_it_work.ipynb`](./00_onboarding/00c_see_it_work.ipynb) is a 5-minute offline demo of what you'll build, and [`00b_course_overview.ipynb`](./00_onboarding/00b_course_overview.ipynb) has the full module map and an interactive time estimator.

> 🧑‍🏫 **Teaching this as a semester course?** The fast track fits a 12-lecture × 180-minute format almost exactly — see the [suggested lecture plan](./fast_track/README.md#-teaching-plan-12-lectures--180-minutes) in `fast_track/`.

---

## 📚 Curriculum

| Module | Lessons | Focus |
|---|:---:|---|
| [**0 · Onboarding**](./00_onboarding/) | — | Setup, orientation, 5-minute demo |
| [**1 · Foundations**](./01_foundations/) | 1–6 (+A1) | Variables, control flow, lists, dicts, functions, classes; a mixed review as an appendix |
| [**2 · Data Science**](./02_data_science/) | 7–11 (+A1–A8) | pandas, NumPy, seaborn/matplotlib, statistics, time series; appendices on forecasting models, regression, data cleaning, exploratory data analysis, and a mixed review |
| [**3 · Real-world I/O**](./03_real_world_io/) | 12–13 | HTTP/APIs, SQL, data validation |
| [**4 · Web Scraping**](./04_webscraping/) | 14–16 | Scraping fundamentals (BeautifulSoup, `robots.txt`, politeness), Firecrawl managed scraping, and the OpenAlex open scholarly API — all 100% offline |
| [**5 · Machine Learning**](./05_machine_learning/) | 17–19 | scikit-learn, cross-validation &amp; hyperparameter tuning, model evaluation, feature engineering |
| [**6 · Deep Learning with PyTorch**](./06_pytorch/) | 20–22 | Tensors, autograd &amp; the training loop; overfitting, regularization &amp; schedules; embeddings, an honest bake-off vs gradient boosting, a sklearn-style wrapper &amp; serving |
| [**7 · Industry Applications**](./07_industry_applications/) | 23–26 (+A1–A14) | Churn/CLV, fraud, segmentation + recommenders, demand &amp; maintenance; full-weight appendices on pricing &amp; elasticity, A/B testing, credit risk, causal inference &amp; uplift; a business-function tour (HR, receivables &amp; cash-flow, sales pipeline, procurement); and growth &amp; operations (marketing mix, service ops &amp; Erlang C, routing &amp; allocation, insurance pricing, product analytics, bandits) |
| [**8 · AI Engineering**](./08_ai_engineering/) | 27–32 | LLM fundamentals, prompts, RAG, agents, document processing, eval &amp; observability |
| [**9 · Building AI POCs**](./09_building_ai_pocs/) | 33–36 | Copilot setup, three POCs, RAG deep dive, vector DBs + agentic AI |
| [**10 · Agents, Tools &amp; MCP**](./10_agents_tools_mcp/) | 37–40 (+A1–A2) | Agent architectures, robust tools, the Model Context Protocol, multi-agent systems; appendices on agent harnesses: build one in Python, then a guide to Claude Code, Codex, Antigravity and others |
| [**11 · NLP (Text Analytics)**](./11_nlp/) | 41–43 | Topic modeling (BERTopic, STREAM) &amp; sentiment analysis (VADER → classical → transformers) |
| [**12 · Optional: DeepTab**](./12_deeptab/) | 44 | Deep learning for tabular data — Mamba/FT-Transformer/SAINT… behind a scikit-learn API |
| [**13 · Production**](./13_production/) | 45–46 | Packaging notebooks into projects, scheduling |
| [**14 · CI/CD &amp; Deployment**](./14_cicd/) | 3 labs | Docker, Compose, GitHub Actions, registries, DNS, reverse proxies, HTTPS, Ubuntu deployment — a self-contained mini-book + 3 hands-on lab notebooks + runnable example app |
| [**15 · Capstones**](./15_capstones/) | 47–48 | Two end-to-end projects (analytics + AI assistant) |
| [**16 · Business AI**](./16_business_ai/) | 49–52 | Digital transformation, architecture, AI-assisted dev, governance |
| [**17 · Optional: Django**](./17_django/) | 2 labs | Wrap a model in a real web app — ORM, admin, forms, a JSON API — a self-contained mini-book + 2 hands-on lab notebooks + runnable example app |
| [**18 · Optional: Compound AI Evaluation**](./18_compound_ai_evaluation/) | 53 + 1 lab | Which pipeline knob drives quality? Factorial designs, replication, ANOVA attribution &amp; Pareto frontiers with [CAFE](https://cafe-ai.de) — plus a hands-on lab running a factorial study on the capstone assistant |
| [**19 · Optional: Containers &amp; Docker**](./19_containers_docker/) | 1 lab | What a container *is*: images &amp; layers, OverlayFS, namespaces &amp; cgroups, data-science Dockerfiles, volumes &amp; networking — a mini-book + offline lab; pairs with Module 14 and can be read before it |
| [**20 · Optional: Typed Decision Models**](./20_typed_decision_models/) | 54 + 1 lab (+A1) | Models that answer with probabilities instead of text: typed questions, checks, thresholds from costs, calibration, cascades, a lab that tests 15 judges for bias, and a guide to the real services |

> **36 optional appendices** (classical → deep-learning → foundation-model forecasting, regression analysis, data cleaning, exploratory data analysis, two mixed reviews, PyTorch, pricing &amp; elasticity, A/B testing, credit-risk scorecards, causal inference &amp; uplift, Module 7's business-function tour — HR, finance, sales, procurement — and its growth &amp; operations set — marketing mix, service operations, routing, insurance, product analytics, bandits — vector stores, RAG/agent frameworks, agent harnesses, decision-model services) live beside their modules — all runnable offline. **Modules 11–12 are optional, reference-style tracks** (text analytics + deep tabular), and **Modules 17 (Django), 18 (Compound AI Evaluation), 19 (Containers &amp; Docker) and 20 (Typed Decision Models)** are optional closers — all fully offline. **Module 6 (PyTorch)** is the full-lesson treatment of the Module 5 appendix mini-track (A1–A3). Nearly every module also ships a short **[5-question quiz](./quizzes/)** to check what stuck; short on time? The **[fast track](./fast_track/)** condenses the whole course into 22 notebooks (~26.5 h).

---

## 🗂️ Repository layout

| Path | Contents |
|---|---|
| `00_onboarding/` … `20_typed_decision_models/` | The complete course — modules 0–20 in learning order, lessons 1–54 + 36 appendices |
| `11_nlp/`, `12_deeptab/` | Optional reference tracks — text analytics (NB 41–43) &amp; deep tabular learning (NB 44) |
| `14_cicd/` | CI/CD, Docker &amp; deployment mini-book — 14 chapters + 3 hands-on lab notebooks + a runnable example app |
| `17_django/` | Optional: Django for AI web apps — mini-book (7 chapters) + 2 hands-on lab notebooks + a runnable example app, ChurnScope |
| `18_compound_ai_evaluation/` | Optional: Compound AI Evaluation — factorial studies, replication &amp; statistical attribution for AI pipelines with [CAFE](https://github.com/fabian-lu/Cafe) (lesson 53 + 1 lab, offline; library install optional) |
| `19_containers_docker/` | Optional: Containers &amp; Docker from first principles — mini-book (8 chapters incl. exercise bank) + 1 offline lab notebook; the fundamentals deep-dive behind Module 14 |
| `20_typed_decision_models/` | Optional: Typed Decision Models — probabilities instead of paragraphs: questions, thresholds, calibration, cascades and a bias audit of 15 judges (lesson 54 + 1 lab + 1 appendix, offline) |
| `04_webscraping/` | Web scraping — fundamentals (BeautifulSoup, `robots.txt`), Firecrawl, and the OpenAlex open API (lessons 14–16, all offline) |
| `06_pytorch/` | Deep Learning with PyTorch — tensors → autograd → the training loop, training craft, embeddings + bake-off + serving (lessons 20–22, all offline) |
| `fast_track/` | The fast track — 22 trimmed notebooks (~26.5 h): 14 core essentials + 8 breadth extensions |
| `quizzes/` | 18 short multiple-choice quizzes — one per content module |
| `data/` | Sample CSVs (support_ops, api_log, customer_feedback) for `read_csv` practice, two small real datasets and the recorded answers of 15 AI judges; see [Datasets](#-datasets) |
| `course_slides/` | **The lecture decks:** AI-Assisted Coding, LLMs, RAG &amp; Agentic AI, and one introductory deck for each of the modules 1–20 (lecture part + linked appendix; slides PDF + LaTeX source with speaker notes); see [Course slides](#-course-slides) |
| `slides/` | Course-overview deck + short companion decks for individual notebooks (NB 27, 49–52) (PDF + LaTeX source) |
| `scripts/` | Helpers — validate/execute every checkpoint (`test_checkpoints.py`), run every notebook end-to-end, regenerate the hero banner, check NB-number references and relative links |
| `docs/` | Course-design notes (pedagogical review, module-descriptor coverage) |
| `docs_site/` | Sphinx documentation site — every module guide + the mini-book chapters as a browsable website; see [Documentation site](#-documentation-site) |
| `llm_providers.py` | Unified interface to OpenAI, Anthropic, Google, Mistral, OpenRouter, Ollama, LM Studio (+ offline `MockLLM`) |
| `tests/` | Offline unit tests for `llm_providers.py` — `python -m pytest tests/` |
| `previous_versions/` | The legacy flat 19-notebook layout, archived |

---

## 📊 Datasets

The course is **offline-first and reproducible**: almost every dataset is **synthetic and generated inline** from a fixed random seed, so each run produces identical data with **zero downloads**. One fictional world ties them together — a SaaS company running an **AI customer-support operation** — and its tables (customers, support tickets, API-cost logs, feedback, payments) recur from module to module, so you re-meet familiar data as the techniques get harder. Three of those synthetic tables are also dumped to `data/*.csv` so you can practise `pd.read_csv` against real files; two small **real** datasets (Palmer Penguins, UCI Bike Sharing) are bundled there too, for the optional *📊 try it on real data* sections and for appendix A7 of Module 2; Module 20 works with the recorded answers of 15 real models; and a few lessons deliberately reach for live public APIs where that *is* the point.

> **Output convention.** The quantitative teaching notebooks ship **with their figures rendered**, so every chart is viewable directly on GitHub and in Colab before you run a single cell. Deterministic seeds mean re-running a notebook reproduces the same figures; if you re-run and commit, keep the rendered outputs in place.

### Bundled sample files

Small enough to travel with the repo (see [`data/README.md`](./data/README.md)). The first three are disk copies of data the notebooks build inline; the next two are small **real** datasets bundled for the optional *try it on real data* sections and for appendix A7 of Module 2. The last one holds recorded answers of real models. Its licence allows no commercial use.

| File | Rows | What it is | Used by |
|---|---|---|---|
| `data/api_log.csv` | 50 | LLM API request log — `model`, `segment`, `quarter`, `tokens_in/out`, `latency_ms` | NB 7 — Pandas fundamentals |
| `data/support_ops.csv` | 60 | Support-ops metrics by channel & month — tickets, automation rate, latency, satisfaction, cost | disk copy of the data NB 47 (Capstone A) builds inline |
| `data/customer_feedback.csv` | 15 | Labelled feedback — `text`, `sentiment`, `topic` | sample mirroring the inline data in NB 17 & NB 28 |
| `data/penguins.csv` | 344 | **Real** — Palmer Penguins: 3 species' bill/flipper/mass measurements, with real missing values · CC0 | NB 9 — Visualization, DS A7 — Exploratory data analysis |
| `data/bike_sharing_daily.csv` | 731 | **Real** — UCI Bike Sharing: daily rentals 2011–12 with weather & calendar features · CC BY 4.0 | NB 26 — Demand forecasting, DS A7 — Exploratory data analysis |
| `data/tdm_judge_answers.csv.gz` | 9,927 | **Real** — eight decision models and seven LLMs judge pairs of replies; an extract from the data of [arXiv:2610.18122](https://arxiv.org/abs/2610.18122) · CC BY-NC-SA 4.0 | NB 54 and Lab 01 of Module 20 |

### Synthetic datasets, by theme

All generated inline (no downloads), grouped by the business problem they illustrate:

| Theme | What's in it | Notebooks |
|---|---|---|
| **SaaS customer churn** | The course backbone — tenure, charges, support tickets, usage, contract, region, churn label (+ a revenue target) | NB 17–23, 44 |
| **LLM cost & latency logs** | Support calls tagged by model & channel with tokens, cost, latency, satisfaction | NB 7–9 |
| **Support operations** | Tickets across five channels (Email/Chat/Phone/Web/Social), queried in an in-memory SQLite DB | NB 13, 30, 47 |
| **A messy export** | One month of support tickets with ten spellings for three channels, codes instead of numbers, duplicates and gaps, plus the true values to check the result | DS A6 |
| **Fraud / payments** | One row per transaction, with planted fraud patterns (night spend, new-device takeover) | NB 24 |
| **Customer segmentation** | Customers drawn from hidden archetypes for clustering + recommendations | NB 25 |
| **Demand & maintenance** | Short demand series (lag & rolling features) plus predictive-maintenance signals | NB 26 |
| **Business-function deep dives** | Weekly SKU price/volume panels, simulated experiments, trade-credit applications, both potential outcomes for uplift, censored employee records, an invoice ledger, a CRM stage-history log and PO lines — each with ground truth planted for the notebook to recover | IA A1–A8 |
| **Growth & operations** | Channel spend with planted adstock/saturation, half-hourly contact-centre arrivals, a field-service board with historical trip times, an insurance book with exposure and a fat claims tail, a self-serve signup funnel with cohorts, and simulated bandit sessions | IA A9–A14 |
| **Time-series forecasting** | Daily product-search series with trend & seasonality (classical → Prophet → DL → foundation models) | NB 11, DS A1–A4 |
| **Customer feedback & reviews** | Piles of short product reviews, support tickets and survey notes for topic models + sentiment | NB 41–43, 48 |
| **RAG document corpora** | Small knowledge bases / product catalogues chunked, embedded and retrieved | NB 29, 35, 36 |
| **Invoices & documents** | Synthetic messy invoices for an extraction pipeline | NB 31 |
| **Golden eval sets** | Tiny labelled sets for evaluating and triaging an AI feature | NB 32 |
| **Agent / copilot data** | A support copilot's lookup numbers + docs, exposed as tools / MCP resources | NB 37–40 |
| **POC & app demo data** | ~500 synthetic customer rows, a product catalogue, and random embedding vectors that seed the POC apps | NB 33, 34, 36 |
| **Vision & sequences (PyTorch)** | Toy 8×8 "digit" images, a synthetic sequence task, and tiny text-intent/support-note sets | ML A2, A3, NB 22 (stretch) |
| **Business case studies** | *Meridian*, a fictional 400-person B2B SaaS, for transformation & governance scenarios, and its support bot in Module 20 | NB 49–52, 54 |

### Real data & live services — the few exceptions

- **scikit-learn toy sets** — Iris & Wine (NB 17) and Breast Cancer (NB 18), used briefly to anchor the classic ML examples before switching to the synthetic SaaS data.
- **Live public APIs** *(no key required)* — Open-Meteo (weather — the running example) and JSONPlaceholder (a fake REST API) in NB 12; **Firecrawl** web scraping into a RAG-ready dataset in the I/O appendix.
- **Pretrained models** *(models, not datasets — fetched on first use when online, each with an offline fallback)* — sentence-transformers embeddings and small Hugging Face transformers in the embeddings/NLP lessons.
- **`MockLLM`** — not a dataset, but the deterministic offline model that *produces* the text/JSON for 16 of the AI notebooks; swap one line in [`llm_providers.py`](./llm_providers.py) to call a real model instead (OpenAI, Anthropic, Google, Mistral, OpenRouter, Ollama, LM Studio).

### Going further — real datasets to drop in

If you want to take a lesson onto real data, these fit the course's themes and mostly load in one line (cached after the first fetch):

| Dataset | Load / source | Pairs with | Licence |
|---|---|---|---|
| **California Housing** | `sklearn.datasets.fetch_california_housing()` | M5 regression (17–18) | public |
| **20 Newsgroups** | `sklearn.datasets.fetch_20newsgroups()` | M11 topic modeling (41–42) | public |
| **statsmodels series** (CO₂, sunspots, Nile) | `statsmodels.datasets.co2.load_pandas()` | M2 stats & forecasting (10–11, A1–A4) | public |
| **Telco Customer Churn** | [Kaggle `blastchar/telco-customer-churn`](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) · 7,043 rows | M5–M7 churn (17–23), M12 (44) | IBM sample |
| **RAG Mini-Wikipedia** | `load_dataset("rag-datasets/rag-mini-wikipedia")` · corpus + Q/A | M8–M9 RAG (29, 35, 36) | CC BY 3.0 |
| **Twitter Financial News Sentiment** | `load_dataset("zeroshot/twitter-financial-news-sentiment")` | M11 sentiment (43) | MIT |
| **Adult / Census Income** | `sklearn.datasets.fetch_openml("adult", version=2)` | M16 governance & fairness (52), M12 (44) | public |
| **Online Retail II** | [UCI #502](https://archive.ics.uci.edu/dataset/502/online+retail+ii) · ~1M rows | M2 pandas-at-scale, M3 SQL (13), M7 RFM/CLV (25) | CC BY 4.0 |
| **Credit Card Fraud** (ULB) | [Kaggle `mlg-ulb/creditcardfraud`](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) · 0.17% fraud | M7 fraud (24) | DbCL v1.0 |

> **Key-free public APIs** for Module 3 (NB 12), beyond Open-Meteo: **Frankfurter** (FX rates), **USGS earthquakes** (GeoJSON), and **Hacker News** — each returns a different JSON shape to practise on.

---

## 📓 How each notebook works

A consistent six-part template:

> 🎯 **Objectives** + ✅ **prerequisites** → numbered **concept sections** (prose + runnable code), interleaved with ✋ **quick-exercise checkpoints** → 🧪 **practice exercises** (incl. a 🐞 debug-me) → 🧠 **stretch exercises** A–D → 🎁 **bonus mini-project** → ✅ **self-assessment** + 🚀 **next step**

Every exercise — **300+ across the course** — ships with a worked solution and the *reasoning* behind it.

### ✋ In-lesson checkpoints — designed for interactive teaching

Beyond the end-of-lesson exercise bank, each lesson embeds short **✋ Quick exercise** checkpoints at natural section breaks — roughly one every ~20 minutes of material. They turn a lecture into a rhythm: **teach ~20 min → pause for a ~2-minute hands-on exercise → teach again.**

Each checkpoint is a self-contained three-cell block:

1. **Prompt** — a focused, business/AI-flavoured task, solvable with *only* what the lesson has covered up to that point.
2. **`# ✍️ Your turn`** — a scaffolded starter cell to fill in.
3. **✅ Solution** — a collapsible answer with a one-line explanation.

There are **425 of these across the course** (3–5 per core lesson, 6 each in the appendices on data cleaning and data exploration, 3 per fast-track lesson, 4 per CI/CD &amp; Django lab, per web-scraping and PyTorch lesson, in the compound-AI-evaluation lesson, 6 + 3 in the lesson and the lab on decision models, and 7 + 3 in the two agent-harness appendices), and every code solution has been **executed in a fresh Jupyter kernel to verify it actually runs** (the few file-content solutions — `__init__.py`, pytest, `pyproject.toml` — are validated by inspection). Run the structure-and-syntax check yourself with `python scripts/test_checkpoints.py`, or the full kernel test with `python scripts/test_checkpoints.py --exec`. They run 100% offline like everything else — no API key or network needed. Self-paced learners solve each one as they reach it; instructors use them as the built-in "pause and try" beats of a class. In the conceptual Business-AI lessons (49–52) the middle cell is a short written reflection/decision task instead of code.

> 🧑‍🏫 **Teaching live?** Lecture for ~20 minutes, then jump to the next ✋ checkpoint and give the room ~2 minutes to try it before you reveal the solution. With 3–4 per lesson, a 90-minute class gets several natural interactive breaks — no prep required.

Two more conventions you'll see throughout:

- **Charts take a few lines, not a page.** Plots are drawn with pandas `.plot()`, seaborn one-liners (`hue=` instead of loops, `sns.heatmap(cm, annot=True)` for matrices), and scikit-learn's `*Display` helpers — raw matplotlib appears only for final tweaks and multi-panel layouts.
- **Diagrams travel with the notebook.** Explanatory figures (the train/test split, 5-fold cross-validation, the GridSearchCV flow, RAG pipelines, MCP host/client/server topology, walk-forward backtesting, …) are embedded as attachments inside the `.ipynb` files, so they render on GitHub, in Colab, and locally with no extra image files.

---

## 🔌 LLM providers

Notebooks 27–32 and 48 run **entirely offline**. NB 28, 29, 31, 32 and 48 use a built-in `MockLLM`; for a real model, swap one line as shown in the guide below. (NB 27 calls no model, and the agent in NB 30 needs the provider's own tool API.) The unified interface in [`llm_providers.py`](./llm_providers.py) supports these providers:

| Provider | Class | When to use |
|---|---|---|
| 🟢 OpenAI | `OpenAILLM(model="gpt-6-luna")` | Reliable default |
| 🟠 Anthropic | `AnthropicLLM(model="claude-haiku-5-5")` | Long context, careful tone |
| 🔵 Google | `GoogleLLM(model="gemini-3.5-flash-lite")` | Free tier to start with |
| 🟣 Ollama | `OllamaLLM(model="llama3.2:3b")` | Local — no internet, key, or cost |
| ⚪ Mistral | `get_llm("mistral")` | European provider |
| ⚪ OpenRouter | `get_llm("openrouter", model="openai/gpt-oss-120b")` | Hundreds of models with one key |
| ⚪ LM Studio | `get_llm("lmstudio", model="...")` | Local, with a graphical interface |
| ⚪ Any other server | `get_llm("compatible")` | Your own or your university's server (`LLM_BASE_URL`) |

**Every provider offers several models.** `show_models()` prints a selection; for Ollama, for example, `llama3.2:3b`, `ministral-3:3b`, `qwen3.5:4b`, `ministral-3:8b`, `qwen3.5:9b` and `gpt-oss:20b`. Pass the one you want as `model=`.

Set the matching `*_API_KEY` env var for hosted providers (never inline). See [`08_ai_engineering/A1_llm_providers_guide.ipynb`](./08_ai_engineering/A1_llm_providers_guide.ipynb) for setup and cost notes. **Never commit API keys.**

---

## ▶️ Open any notebook in Colab

Every notebook below runs in [Google Colab](https://colab.research.google.com/) with one click — no install, no download. Expand a module and click a badge to open it. **Sign in with a free Google account** the first time you run a cell — Colab needs it to give you a cloud runtime.

<sub>The **144 notebooks** counted throughout this README are exactly the ones indexed here for Colab — the course modules (0–20), the [quizzes](quizzes/), and the [fast-track](fast_track/) variants. Archived material under [`previous_versions/`](previous_versions/) is not included in that count.</sub>

<details>
<summary><b>0 · Onboarding</b> &nbsp;·&nbsp; 5 notebooks</summary>

| Notebook | Open |
|---|---|
| `00_master_onboarding.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/00_onboarding/00_master_onboarding.ipynb) |
| `00b_course_overview.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/00_onboarding/00b_course_overview.ipynb) |
| `00c_see_it_work.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/00_onboarding/00c_see_it_work.ipynb) |
| `00d_command_line_basics.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/00_onboarding/00d_command_line_basics.ipynb) |
| `00e_git_and_github_basics.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/00_onboarding/00e_git_and_github_basics.ipynb) |

</details>


<details>
<summary><b>1 · Foundations</b> &nbsp;·&nbsp; 7 notebooks</summary>

| Notebook | Open |
|---|---|
| `01_python_basics.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/01_foundations/01_python_basics.ipynb) |
| `02_control_structures.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/01_foundations/02_control_structures.ipynb) |
| `03_lists_data_structures.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/01_foundations/03_lists_data_structures.ipynb) |
| `04_dictionaries_advanced.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/01_foundations/04_dictionaries_advanced.ipynb) |
| `05_functions_modules.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/01_foundations/05_functions_modules.ipynb) |
| `06_classes_and_oop.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/01_foundations/06_classes_and_oop.ipynb) |
| `A1_mixed_review_python.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/01_foundations/A1_mixed_review_python.ipynb) |

</details>


<details>
<summary><b>2 · Data Science</b> &nbsp;·&nbsp; 13 notebooks</summary>

| Notebook | Open |
|---|---|
| `07_pandas_fundamentals.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/02_data_science/07_pandas_fundamentals.ipynb) |
| `08_numpy_fundamentals.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/02_data_science/08_numpy_fundamentals.ipynb) |
| `09_matplotlib_basics.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/02_data_science/09_matplotlib_basics.ipynb) |
| `10_statistics_basics.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/02_data_science/10_statistics_basics.ipynb) |
| `11_time_series_forecasting.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/02_data_science/11_time_series_forecasting.ipynb) |
| `A1_forecasting_classical.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/02_data_science/A1_forecasting_classical.ipynb) |
| `A2_forecasting_prophet_libraries.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/02_data_science/A2_forecasting_prophet_libraries.ipynb) |
| `A3_forecasting_deep_learning.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/02_data_science/A3_forecasting_deep_learning.ipynb) |
| `A4_forecasting_foundation_models.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/02_data_science/A4_forecasting_foundation_models.ipynb) |
| `A5_regression_analysis.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/02_data_science/A5_regression_analysis.ipynb) |
| `A6_data_cleaning.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/02_data_science/A6_data_cleaning.ipynb) |
| `A7_exploratory_data_analysis.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/02_data_science/A7_exploratory_data_analysis.ipynb) |
| `A8_mixed_review_data.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/02_data_science/A8_mixed_review_data.ipynb) |

</details>


<details>
<summary><b>3 · Real-world I/O</b> &nbsp;·&nbsp; 4 notebooks</summary>

| Notebook | Open |
|---|---|
| `12_apis_and_http.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/03_real_world_io/12_apis_and_http.ipynb) |
| `13_sql_fundamentals.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/03_real_world_io/13_sql_fundamentals.ipynb) |
| `A1_web_scraping_firecrawl.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/03_real_world_io/A1_web_scraping_firecrawl.ipynb) |
| `A2_duckdb_polars.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/03_real_world_io/A2_duckdb_polars.ipynb) |

</details>


<details>
<summary><b>4 · Web Scraping</b> &nbsp;·&nbsp; 3 notebooks</summary>

| Notebook | Open |
|---|---|
| `14_web_scraping_fundamentals.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/04_webscraping/14_web_scraping_fundamentals.ipynb) |
| `15_scraping_with_firecrawl.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/04_webscraping/15_scraping_with_firecrawl.ipynb) |
| `16_openalex_scholarly_data.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/04_webscraping/16_openalex_scholarly_data.ipynb) |

</details>


<details>
<summary><b>5 · Machine Learning</b> &nbsp;·&nbsp; 8 notebooks</summary>

| Notebook | Open |
|---|---|
| `17_sklearn_basics.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/05_machine_learning/17_sklearn_basics.ipynb) |
| `18_model_evaluation.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/05_machine_learning/18_model_evaluation.ipynb) |
| `19_feature_engineering.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/05_machine_learning/19_feature_engineering.ipynb) |
| `A1_pytorch_foundations.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/05_machine_learning/A1_pytorch_foundations.ipynb) |
| `A2_pytorch_vision_and_sequences.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/05_machine_learning/A2_pytorch_vision_and_sequences.ipynb) |
| `A3_pytorch_fine_tuning.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/05_machine_learning/A3_pytorch_fine_tuning.ipynb) |
| `A4_tabpfn_priorlab.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/05_machine_learning/A4_tabpfn_priorlab.ipynb) |
| `A5_conformal_prediction.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/05_machine_learning/A5_conformal_prediction.ipynb) |

</details>


<details>
<summary><b>6 · Deep Learning with PyTorch</b> &nbsp;·&nbsp; 3 notebooks</summary>

| Notebook | Open |
|---|---|
| `20_pytorch_fundamentals.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/06_pytorch/20_pytorch_fundamentals.ipynb) |
| `21_training_neural_networks.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/06_pytorch/21_training_neural_networks.ipynb) |
| `22_pytorch_in_practice.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/06_pytorch/22_pytorch_in_practice.ipynb) |

</details>


<details>
<summary><b>7 · Industry Applications</b> &nbsp;·&nbsp; 18 notebooks</summary>

| Notebook | Open |
|---|---|
| `23_churn_clv_retention.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/23_churn_clv_retention.ipynb) |
| `24_fraud_anomaly_detection.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/24_fraud_anomaly_detection.ipynb) |
| `25_segmentation_recommenders.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/25_segmentation_recommenders.ipynb) |
| `26_demand_maintenance.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/26_demand_maintenance.ipynb) |
| `A1_pricing_promotions.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A1_pricing_promotions.ipynb) |
| `A2_experiments_ab_testing.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A2_experiments_ab_testing.ipynb) |
| `A3_credit_risk_scorecards.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A3_credit_risk_scorecards.ipynb) |
| `A4_causal_uplift.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A4_causal_uplift.ipynb) |
| `A5_people_analytics.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A5_people_analytics.ipynb) |
| `A6_finance_ar_cashflow.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A6_finance_ar_cashflow.ipynb) |
| `A7_sales_pipeline.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A7_sales_pipeline.ipynb) |
| `A8_procurement_spend.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A8_procurement_spend.ipynb) |
| `A9_marketing_mix.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A9_marketing_mix.ipynb) |
| `A10_service_operations.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A10_service_operations.ipynb) |
| `A11_routing_allocation.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A11_routing_allocation.ipynb) |
| `A12_insurance_pricing.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A12_insurance_pricing.ipynb) |
| `A13_product_analytics.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A13_product_analytics.ipynb) |
| `A14_bandits_adaptive.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/07_industry_applications/A14_bandits_adaptive.ipynb) |

</details>


<details>
<summary><b>8 · AI Engineering</b> &nbsp;·&nbsp; 9 notebooks</summary>

| Notebook | Open |
|---|---|
| `27_llm_fundamentals.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/08_ai_engineering/27_llm_fundamentals.ipynb) |
| `28_ai_workflows.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/08_ai_engineering/28_ai_workflows.ipynb) |
| `29_embeddings_retrieval.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/08_ai_engineering/29_embeddings_retrieval.ipynb) |
| `30_tools_and_agents.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/08_ai_engineering/30_tools_and_agents.ipynb) |
| `31_document_processing.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/08_ai_engineering/31_document_processing.ipynb) |
| `32_ai_evaluation_observability.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/08_ai_engineering/32_ai_evaluation_observability.ipynb) |
| `A1_llm_providers_guide.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/08_ai_engineering/A1_llm_providers_guide.ipynb) |
| `A2_vector_stores_survey.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/08_ai_engineering/A2_vector_stores_survey.ipynb) |
| `A3_rag_and_agent_frameworks.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/08_ai_engineering/A3_rag_and_agent_frameworks.ipynb) |

</details>


<details>
<summary><b>9 · Building AI POCs</b> &nbsp;·&nbsp; 4 notebooks</summary>

| Notebook | Open |
|---|---|
| `33_from_setup_to_first_poc.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/09_building_ai_pocs/33_from_setup_to_first_poc.ipynb) |
| `34_three_pocs_growing_complexity.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/09_building_ai_pocs/34_three_pocs_growing_complexity.ipynb) |
| `35_rag_pipeline_deep_dive.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/09_building_ai_pocs/35_rag_pipeline_deep_dive.ipynb) |
| `36_vector_db_and_agentic_ai.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/09_building_ai_pocs/36_vector_db_and_agentic_ai.ipynb) |

</details>


<details>
<summary><b>10 · Agents, Tools & MCP</b> &nbsp;·&nbsp; 6 notebooks</summary>

| Notebook | Open |
|---|---|
| `37_agent_architectures.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/10_agents_tools_mcp/37_agent_architectures.ipynb) |
| `38_designing_robust_tools.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/10_agents_tools_mcp/38_designing_robust_tools.ipynb) |
| `39_model_context_protocol.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/10_agents_tools_mcp/39_model_context_protocol.ipynb) |
| `40_multi_agent_systems.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/10_agents_tools_mcp/40_multi_agent_systems.ipynb) |
| `A1_agent_harnesses.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/10_agents_tools_mcp/A1_agent_harnesses.ipynb) |
| `A2_agent_harness_guide.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/10_agents_tools_mcp/A2_agent_harness_guide.ipynb) |

</details>


<details>
<summary><b>11 · NLP (Text Analytics)</b> &nbsp;·&nbsp; 3 notebooks</summary>

| Notebook | Open |
|---|---|
| `41_topic_modeling_bertopic.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/11_nlp/41_topic_modeling_bertopic.ipynb) |
| `42_topic_modeling_stream.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/11_nlp/42_topic_modeling_stream.ipynb) |
| `43_sentiment_analysis.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/11_nlp/43_sentiment_analysis.ipynb) |

</details>


<details>
<summary><b>12 · Optional: DeepTab</b> &nbsp;·&nbsp; 1 notebook</summary>

| Notebook | Open |
|---|---|
| `44_deeptab_tabular_deep_learning.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/12_deeptab/44_deeptab_tabular_deep_learning.ipynb) |

</details>


<details>
<summary><b>13 · Production</b> &nbsp;·&nbsp; 2 notebooks</summary>

| Notebook | Open |
|---|---|
| `45_from_notebook_to_project.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/13_production/45_from_notebook_to_project.ipynb) |
| `46_scheduling_orchestration.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/13_production/46_scheduling_orchestration.ipynb) |

</details>


<details>
<summary><b>14 · CI/CD &amp; Deployment *(labs — mini-book module)*</b> &nbsp;·&nbsp; 3 notebooks</summary>

| Notebook | Open |
|---|---|
| `lab01_docker_and_compose.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/14_cicd/lab01_docker_and_compose.ipynb) |
| `lab02_ci_pipeline_github_actions.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/14_cicd/lab02_ci_pipeline_github_actions.ipynb) |
| `lab03_deploy_dns_https_monitoring.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/14_cicd/lab03_deploy_dns_https_monitoring.ipynb) |

</details>


<details>
<summary><b>15 · Capstones</b> &nbsp;·&nbsp; 2 notebooks</summary>

| Notebook | Open |
|---|---|
| `47_capstone_analytics.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/15_capstones/47_capstone_analytics.ipynb) |
| `48_capstone_ai_assistant.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/15_capstones/48_capstone_ai_assistant.ipynb) |

</details>


<details>
<summary><b>16 · Business AI</b> &nbsp;·&nbsp; 4 notebooks</summary>

| Notebook | Open |
|---|---|
| `49_digital_transformation.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/16_business_ai/49_digital_transformation.ipynb) |
| `50_architecture_patterns.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/16_business_ai/50_architecture_patterns.ipynb) |
| `51_ai_assisted_software_development.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/16_business_ai/51_ai_assisted_software_development.ipynb) |
| `52_bpm_governance_poc_mvp.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/16_business_ai/52_bpm_governance_poc_mvp.ipynb) |

</details>


<details>
<summary><b>17 · Optional: Django *(labs — mini-book module)*</b> &nbsp;·&nbsp; 2 notebooks</summary>

| Notebook | Open |
|---|---|
| `lab01_django_in_a_notebook.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/17_django/lab01_django_in_a_notebook.ipynb) |
| `lab02_serving_a_model_with_auth.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/17_django/lab02_serving_a_model_with_auth.ipynb) |

</details>


<details>
<summary><b>18 · Optional: Compound AI Evaluation (CAFE)</b> &nbsp;·&nbsp; 2 notebooks</summary>

| Notebook | Open |
|---|---|
| `53_compound_ai_evaluation_cafe.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/18_compound_ai_evaluation/53_compound_ai_evaluation_cafe.ipynb) |
| `lab01_factorial_capstone_eval.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/18_compound_ai_evaluation/lab01_factorial_capstone_eval.ipynb) |

</details>


<details>
<summary><b>19 · Optional: Containers &amp; Docker</b> &nbsp;·&nbsp; 1 notebook</summary>

| Notebook | Open |
|---|---|
| `lab01_container_anatomy.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/19_containers_docker/lab01_container_anatomy.ipynb) |

</details>


<details>
<summary><b>20 · Optional: Typed Decision Models</b> &nbsp;·&nbsp; 3 notebooks</summary>

| Notebook | Open |
|---|---|
| `54_typed_decision_models.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/20_typed_decision_models/54_typed_decision_models.ipynb) |
| `lab01_judge_bias_audit.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/20_typed_decision_models/lab01_judge_bias_audit.ipynb) |
| `A1_tdm_guide.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/20_typed_decision_models/A1_tdm_guide.ipynb) |

</details>


<details>
<summary><b>🏎️ Fast track</b> &nbsp;·&nbsp; 23 notebooks</summary>

| Notebook | Open |
|---|---|
| `00_fast_track_onboarding.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/00_fast_track_onboarding.ipynb) |
| `01_python_basics.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/01_python_basics.ipynb) |
| `02_control_structures.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/02_control_structures.ipynb) |
| `03_lists_and_dicts.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/03_lists_and_dicts.ipynb) |
| `04_functions.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/04_functions.ipynb) |
| `05_classes_basics.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/05_classes_basics.ipynb) |
| `06_pandas_fundamentals.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/06_pandas_fundamentals.ipynb) |
| `07_visualization_and_stats.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/07_visualization_and_stats.ipynb) |
| `08_sklearn_basics.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/08_sklearn_basics.ipynb) |
| `09_apis_and_sql.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/09_apis_and_sql.ipynb) |
| `10_ai_workflows.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/10_ai_workflows.ipynb) |
| `11_embeddings_and_rag.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/11_embeddings_and_rag.ipynb) |
| `12_tools_and_agents.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/12_tools_and_agents.ipynb) |
| `13_notebook_to_project.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/13_notebook_to_project.ipynb) |
| `14_agents_and_mcp.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/14_agents_and_mcp.ipynb) |
| `15_time_series_and_forecasting.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/15_time_series_and_forecasting.ipynb) |
| `16_model_evaluation_and_feature_engineering.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/16_model_evaluation_and_feature_engineering.ipynb) |
| `17_industry_applications.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/17_industry_applications.ipynb) |
| `18_document_ai_and_observability.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/18_document_ai_and_observability.ipynb) |
| `19_nlp_topic_modeling_and_sentiment.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/19_nlp_topic_modeling_and_sentiment.ipynb) |
| `20_shipping_scheduling_and_deployment.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/20_shipping_scheduling_and_deployment.ipynb) |
| `21_capstone_fast_track.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/21_capstone_fast_track.ipynb) |
| `22_web_scraping.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/fast_track/22_web_scraping.ipynb) |

</details>


<details>
<summary><b>🧠 Quizzes</b> &nbsp;·&nbsp; 18 notebooks</summary>

| Notebook | Open |
|---|---|
| `quiz_01_foundations.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_01_foundations.ipynb) |
| `quiz_02_data_science.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_02_data_science.ipynb) |
| `quiz_03_real_world_io.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_03_real_world_io.ipynb) |
| `quiz_04_webscraping.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_04_webscraping.ipynb) |
| `quiz_05_machine_learning.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_05_machine_learning.ipynb) |
| `quiz_06_pytorch.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_06_pytorch.ipynb) |
| `quiz_07_industry_applications.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_07_industry_applications.ipynb) |
| `quiz_08_ai_engineering.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_08_ai_engineering.ipynb) |
| `quiz_09_building_ai_pocs.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_09_building_ai_pocs.ipynb) |
| `quiz_10_agents_tools_mcp.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_10_agents_tools_mcp.ipynb) |
| `quiz_11_nlp.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_11_nlp.ipynb) |
| `quiz_13_production.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_13_production.ipynb) |
| `quiz_14_cicd.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_14_cicd.ipynb) |
| `quiz_16_business_ai.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_16_business_ai.ipynb) |
| `quiz_17_django.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_17_django.ipynb) |
| `quiz_18_compound_ai_evaluation.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_18_compound_ai_evaluation.ipynb) |
| `quiz_19_containers_docker.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_19_containers_docker.ipynb) |
| `quiz_20_typed_decision_models.ipynb` | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChrisW09/Python-for-AI-Driven-Automation/blob/main/quizzes/quiz_20_typed_decision_models.ipynb) |

</details>


---

## 📖 Documentation site

The course's written documentation — every module guide plus the full mini-book chapters (CI/CD, Django, Containers &amp; Docker) — is published as a browsable **Sphinx** website with search and a navigation sidebar:

<p align="center"><b>→ <a href="https://chrisw09.github.io/Python-for-AI-Driven-Automation/">chrisw09.github.io/Python-for-AI-Driven-Automation</a> ←</b></p>

Every notebook link on the site points back to GitHub, one click from Colab. To build it — and to publish an update — run:

```bash
pip install -r docs_site/requirements.txt
cd docs_site && make html
open _build/html/index.html        # Windows: start _build\html\index.html
```

See [`docs_site/README.md`](./docs_site/README.md) for how the site is generated from the course's own markdown.

---

## 👤 About

<img src="docs/images/profile.jpg" align="right" width="280" alt="Prof. Dr. Christoph Weisser">

I am Christoph Weisser, Professor of Mathematics, specializing in Business Data Science at Hochschule Bielefeld (HSBI), and former Technical Lead Analytics & Artificial Intelligence at BASF. My work focuses on Artificial Intelligence, Generative AI, Business Data Science, and agentic AI systems that bridge research with real-world industrial applications.

Before joining academia, I led international AI initiatives at BASF from strategy through production deployment. Today, I combine research, teaching, open-source software development, and selected industry collaborations to advance the practical application of AI.

I hold two master’s degrees from the University of Oxford and the University of St Andrews and completed the PhD Program in Applied Statistics & Empirical Methods (summa cum laude) at Georg-August-Universität Göttingen. I was awarded scholarships by the Studienstiftung des deutschen Volkes, the Konrad-Adenauer-Stiftung, and the Evangelisches Studienwerk Villigst. I regularly publish research in leading journals and at international conferences and contribute to open-source software.

---

## 📌 Citation

If you use this course or its materials in your teaching, work, or research, please cite it. GitHub's **“Cite this repository”** button (top-right of the [repo page](https://github.com/ChrisW09/Python-for-AI-Driven-Automation)) generates APA and BibTeX automatically from [`CITATION.cff`](./CITATION.cff) — or copy one of the forms below.

**Plain text (APA):**

> Weisser, C. (2026). *Python for AI-Driven Automation & Business Data Science* [Educational course materials]. Hochschule Bielefeld (HSBI). https://github.com/ChrisW09/Python-for-AI-Driven-Automation

**BibTeX:**

```bibtex
@misc{weisser2026python,
  author       = {Weisser, Christoph},
  title        = {Python for {AI}-Driven Automation \& Business Data Science},
  year         = {2026},
  publisher    = {GitHub},
  howpublished = {\url{https://github.com/ChrisW09/Python-for-AI-Driven-Automation}},
  note         = {Hochschule Bielefeld (HSBI)}
}
```

---

## 🤝 Contributing & licence

Spotted a bug or an unclear explanation? **Open an issue or PR** — contributions are welcome. If you're editing notebooks, [`MAINTENANCE.md`](./MAINTENANCE.md) lists the verification gates every change must pass (and the quarterly currency checklist for the few surfaces that track the outside world).

Licensed under the **MIT License** (see [`LICENSE`](./LICENSE)) — use freely for learning, teaching, or anything else. The real datasets in `data/` keep their own licences. One of them, `data/tdm_judge_answers.csv.gz` (Module 20), is under **CC BY-NC-SA 4.0**: name the source, no commercial use, same licence for changed versions. Details are in [`data/README.md`](./data/README.md).

<p align="center"><sub>Happy coding 🚀</sub></p>
