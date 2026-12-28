# Sample datasets

Three kinds of data live here:

1. **Synthetic dumps** — the notebooks generate their data inline (so every run is
   reproducible and 100% offline). These three files are the *same* data dumped to
   disk, so you can practise `pd.read_csv` against a real file instead of building
   one in memory.
2. **Small real datasets** — permissively licensed, bundled so the optional
   "📊 try it on real data" sections in the notebooks also run offline.
3. **Recorded answers of AI models** — what 15 real models answered in a study, so
   that Module 20 can work with real probabilities without a key. This file has a
   **stricter licence** (CC BY-NC-SA 4.0), see below.

## Synthetic dumps

| File | Rows | Schema | Used by |
|---|---|---|---|
| `support_ops.csv` | 60 | `channel`, `month`, `month_num`, `tickets_total`, `tickets_auto`, `automation_rate`, `latency_ms`, `satisfaction`, `cost_per_ticket` | NB 47 (capstone analytics) |
| `api_log.csv` | 50 | `request_id`, `model`, `segment`, `quarter`, `tokens_in`, `tokens_out`, `latency_ms` | NB 7 (pandas fundamentals) |
| `customer_feedback.csv` | 15 | `id`, `text`, `sentiment`, `topic` | sample mirroring the inline data in NB 17 & NB 28 |

## Real datasets (permissively licensed)

| File | Rows | What it is | Used by | Licence |
|---|---|---|---|---|
| `penguins.csv` | 344 | Palmer Penguins — species, island, bill/flipper measurements, body mass, sex (includes real missing values) | NB 9 (visualization), DS A7 (exploratory data analysis) | CC0 |
| `bike_sharing_daily.csv` | 731 | UCI Bike Sharing — daily rental counts (2011–2012) with weather + calendar features | NB 26 (demand forecasting), DS A7 (exploratory data analysis) | CC BY 4.0 |

**Attribution (required by CC BY 4.0).** `bike_sharing_daily.csv` is the `day.csv`
file from the **UCI Bike Sharing Dataset** by Hadi Fanaee-T & João Gama (2013) —
<https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset>. **Palmer Penguins**
(Horst, Hill & Gorman) is released CC0 via the Palmer Station LTER.

**Units and codes of the bike data.** The weather columns are scaled to values between
0 and 1. This is how you get the units back:

| Column | Formula | Unit |
|---|---|---|
| `temp` | `temp * 47 - 8` | °C |
| `atemp` (felt temperature) | `atemp * 66 - 16` | °C |
| `hum` | `hum * 100` | % |
| `windspeed` | `windspeed * 67` | km/h |

`season` 1 is winter, 2 spring, 3 summer and 4 autumn.

The two descriptions by the publishers contradict each other. The formulas and the names of the
seasons above follow the website.
The file `Readme.txt` in the download gives `temp * 41` and `atemp * 50`, and calls season 1
spring. We compared both versions with the weather station at Washington's Reagan National
Airport ([NOAA, USW00013743](https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/USW00013743.csv)):
for `temp`, the website formula is wrong by 0.9 °C on average, the other one by 4.3 °C. No
description names the unit of the wind speed; km/h fits the station. Module 2 A7 shows how to
find such a mistake.

## Recorded answers of AI models (CC BY-NC-SA 4.0, no commercial use)

| File | Rows | What it is | Used by | Licence |
|---|---|---|---|---|
| `tdm_judge_answers.csv.gz` | 9,927 | Eight typed decision models and seven LLMs judge which of two replies is better, on original and on changed prompts | NB 54 and Lab 01 (Module 20) | CC BY-NC-SA 4.0 |

One row is one prompt. The columns:

| Column | Meaning |
|---|---|
| `item` | number of the question (1–972) |
| `set` | `alignment` (439 questions; the preferred reply comes from public preference data) or `fact` (533 questions in maths and science; one reply is clearly written, the other one is confusing) |
| `test`, `variant` | what was changed in the prompt; `original` is the unchanged prompt |
| `target` | the reply that the change is about: `R1` (the better one) or `R2`; empty for originals |
| `send` | 1 or 2: every original prompt was sent twice |
| `r1_label` | whether the better reply R1 was shown as `A` or as `B` |
| `jev`, `kev`, `tev1`, `solar`, `d1`, `pplx`, `clef`, `clef_flash` | probability that A is the better reply (Jev 1.13, Kev 4B, Tev1 4B, Solar Decide, D1, Perplexity Decider, Clef, Clef Flash) |
| `gpt35`, `gpt4o`, `gpt61`, `sonnet55`, `gemini38`, `qwen38`, `haiku55` | the letter that the LLM chose, empty if it gave no verdict |

**Source.** Lukassen, Weisser & Silbersdorff (2026), *Cheap, Consistent, Calibrated, but
Biased? Typed Decision Models as Judges*, [arXiv:2610.18122](https://arxiv.org/abs/2610.18122).
Data: <https://github.com/fabian-lu/TDM_as_a_Judge>. The study builds on the CALM framework
(Ye et al., [arXiv:2410.02736](https://arxiv.org/abs/2410.02736)), and part of its questions
comes from GSM8K, MATH and ScienceQA.

**Licence.** The authors released their data under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), as the licence of
ScienceQA requires. So this file is *not* covered by the MIT licence of the course: name the
source, do not use it commercially, and pass on changed versions under the same licence.

**Changes.** The file is an extract. We took the answers in the format that the study calls
"CALM format", rounded the probabilities to four decimals, and reduced the answers of the LLMs
to their letter. The texts of the questions and replies, the test about the identity of the
author, response times and costs are left out.

**Small differences from the paper.** NB 54 counts a probability of exactly 0.5 as half right,
while the paper leaves it out when it computes the accuracy. Some percentages therefore differ
slightly.

## Loading

```python
import pandas as pd
df = pd.read_csv("data/penguins.csv")   # or any file above
df.head()
```

`pd.read_csv` also opens `.csv.gz` files directly, without unpacking them first.

All files are small on purpose, so they travel with this repo.
For real-world projects you'd point `pd.read_csv` at a much bigger file (or a
database connection); the technique is identical. See the course README's
**[Datasets → Going further](../README.md#-datasets)** section for more real
datasets you can load in one line.
