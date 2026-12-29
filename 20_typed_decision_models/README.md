# Module 20 — Typed Decision Models (optional)

> 🧭  [◀ Containers & Docker](../19_containers_docker/)  ·  [🏠 Course home](../README.md)

> 🎓  **Lecture slides:** [Typed Decision Models](../course_slides/module_20_typed_decision_models.pdf). They introduce the topic in class: one idea per slide, with the details in a linked appendix. The material below then goes deeper.

**Goal:** Many programs ask an LLM for a decision and get a paragraph. A **typed decision model** (TDM) returns the decision itself: you send some material and a question with a fixed list of answers, and you get one probability per answer. No text, nothing to parse, and a fraction of the price. In this module you learn how such a model works, how to turn its probabilities into actions, and how to find out whether you can trust it.

**Estimated time:** 90–100 minutes for the lesson and 75–90 minutes for the lab. The guide (35–45 minutes) is for looking things up.

**Prerequisites:** Module 8, especially NB 28 (structured output) and NB 32 (LLM judges). NB 18 (thresholds and costs of a classifier) helps with Sections 5 and 6. The fictional company Meridian from Module 16 returns as the running example.

```
        ticket + typed questions                       what your program does
   ┌────────────────────────────────┐
   │ noul    refund wanted?         │      ┌──────────┐      p high enough?  ──▶  act alone
   │ choice  which team?            │ ──▶  │   TDM    │ ──▶
   │ score   how urgent?            │      └──────────┘      p too low?      ──▶  stronger model
   └────────────────────────────────┘      one pass,                              or a person
                                           no text         no usable answer? ──▶  a person

      NB 54  build it, check it, set the threshold, measure calibration, save money
      Lab 01 test 15 judges for bias before you trust one
      A1     the real services: formats, prices, pitfalls
```

## A one-minute primer

An LLM writes its answer piece by piece. For *"Which team should handle this ticket?"* this is a detour: there are only four possible answers, and your program needs one of them. A typed decision model reads the ticket once and compares the four answers directly. The result looks like this:

```json
{"type": "choice", "choice": "billing",
 "probabilities": {"billing": 0.95, "technical": 0.02, "account": 0.02, "other": 0.01}}
```

The number is the interesting part. With 0.95 your program can act alone, and with 0.45 it should ask somebody. Where the line lies depends on what a mistake costs. And whether 0.95 really means "right in 95 of 100 cases" is something you have to measure.

TypeSafe's *Jev* made the idea popular in September 2026. By December, OpenAI and Google had their own endpoints, and there were more than forty models, several of them open.

## Notebooks at a glance

| # | Notebook | ⏱ Time | Difficulty | What you'll learn |
|---|---|---|---|---|
| 54 | [`54_typed_decision_models.ipynb`](54_typed_decision_models.ipynb) | 90–100 min | Intermediate–Advanced | The three question types, how a model decides without writing, checks that fail closed, thresholds from costs, calibration and temperature, cascades, and why a valid answer can still be wrong |
| Lab 01 | [`lab01_judge_bias_audit.ipynb`](lab01_judge_bias_audit.ipynb) | 75–90 min | Intermediate–Advanced | Test eight decision models and seven LLMs as judges: noise, wrong reactions, bootstrap over questions, a decision rule with "unclear", the direction of the changes, and a memo that recommends a judge |
| A1 | [`A1_tdm_guide.ipynb`](A1_tdm_guide.ipynb) | 35–45 min | Intermediate · appendix | The real services and open models as of 28 December 2026: request formats, one client for five services, prices, warnings of the providers, independent studies |

## Notebook guide

### 54 · Ask for a Decision, Not a Paragraph — `54_typed_decision_models.ipynb`

Meridian wants to sort its support tickets automatically. You start with the usual way (ask an LLM, search the reply for a team name) and see it send a ticket to the wrong team without any error message. Then you build a small decision model yourself and compare it with recorded answers of a real one. In the second half you work with the recorded answers of 15 real models and find out which of them are honest about their own uncertainty.

**Learning objectives:**
- Turn a business question into a `noul`, `choice` or `score` question
- Explain how a language model can decide without writing text
- Check every answer, and hand the case to a person if anything is wrong
- Derive the threshold for an action from the costs of a mistake and of a check
- Measure calibration (reliability chart, ECE, Brier score) and repair it with a temperature
- Build a cascade of a cheap and an expensive model, and know which errors it cannot find
- Choose between a rule, a trained classifier, a decision model, an LLM and a person

**Sections:** 1 The paragraph in the middle of your program · 2 The contract · 3 What happens inside · 4 Check the answer · 5 From a probability to an action · 6 Calibration · 7 A cascade · 8 A valid answer can still be wrong · 9 Which tool for which decision? · 10 Optional: ask a real model

### Lab 01 · Audit 15 Judges Before You Trust One — `lab01_judge_bias_audit.ipynb`

An automatic judge decides every night which version of Meridian's bot is better. Whatever the judge likes, the bot will learn. So you test the judge first: swap the two replies, add an invented source, change the tone, make a reply longer. Then you count how often the verdict changes although it should not, subtract the noise, and compute an interval. After that you look at *which way* the verdicts go. An emotional tone or an invented source does not impress the judges: they turn away from the reply that has it, even if it is the better one. At the end you recommend a judge in five sentences.

### A1 · Decision Models in Practice — `A1_tdm_guide.ipynb`

A reference for the day on which you call a real model. TypeSafe, OpenRouter, OpenAI, Google and Ollama use four different formats. The guide contains a small client that speaks all of them, a local test server that checks it without the internet, and a table of what the field `confidence` means where. The facts in it age quickly, so it carries a date.

## Everything runs offline

You need no key and no account. The real answers are recorded in [`data/tdm_judge_answers.csv.gz`](../data/README.md). (In Colab, the notebooks load this file from GitHub.) If you like, you can run a real decision model on your own computer with [Ollama](https://ollama.com), free of charge (NB 54, Section 10).

> ⚖️ **A different licence for this data file.** It is an extract from the data of the study [arXiv:2610.18122](https://arxiv.org/abs/2610.18122) and is available under **CC BY-NC-SA 4.0**: name the source, no commercial use, and pass it on under the same conditions. The rest of the course remains under the MIT licence. Details are in [`data/README.md`](../data/README.md).

## Links

- 📄 [arXiv:2610.18122](https://arxiv.org/abs/2610.18122) — Lukassen, Weisser & Silbersdorff, *Cheap, Consistent, Calibrated, but Biased? Typed Decision Models as Judges* (yes, the same Weisser who wrote this course) · [code and data](https://github.com/fabian-lu/TDM_as_a_Judge)
- 📄 [arXiv:2410.02736](https://arxiv.org/abs/2410.02736) — Ye et al., *Justice or Prejudice? Quantifying Biases in LLM-as-a-Judge* (the CALM framework)
- 📄 [arXiv:2609.32160](https://arxiv.org/abs/2609.32160) — Tang & Zheng, *Typed Decision Models: An Early Evidence Audit and Evaluation Checklist*
- 📚 Documentation: [TypeSafe](https://docs.typesafe.ai) · [OpenAI](https://developers.openai.com/api/docs/guides/decisions) · [Google](https://aistudio.google.com/docs/decisions-api) · [Ollama](https://docs.ollama.com/capabilities/decision) · [OpenRouter](https://openrouter.ai/docs)
- 🔗 Related in this course: [NB 18](../05_machine_learning/18_model_evaluation.ipynb) (thresholds) · [A5 Conformal prediction](../05_machine_learning/A5_conformal_prediction.ipynb) (answers with a guarantee) · [NB 32](../08_ai_engineering/32_ai_evaluation_observability.ipynb) (LLM judges) · [NB 53](../18_compound_ai_evaluation/53_compound_ai_evaluation_cafe.ipynb) (evaluate a whole system)

🧠 **Quiz:** [`../quizzes/quiz_20_typed_decision_models.ipynb`](../quizzes/quiz_20_typed_decision_models.ipynb)
