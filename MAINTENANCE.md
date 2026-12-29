# 🔧 Maintenance guide

Almost all of this course is deliberately **stable**: data is generated inline, the heavy vendors are mocked, and everything runs offline — those notebooks don't rot. What drifts is the small set of surfaces that describe the *outside world*: model names, prices, library versions, and regulation dates. This file is the quarterly checklist for exactly those surfaces, plus the verification gates that any edit must pass.

## Quarterly currency pass (~1–2 h)

Work through the table; most quarters most rows need nothing.

| Surface | What to check | Where |
|---|---|---|
| **LLM provider shim** | Default model IDs still current & cheapest-sensible per provider (OpenAI, Anthropic, Google, Mistral, OpenRouter, Ollama); names in `MODEL_OPTIONS` and addresses in `COMPATIBLE_SERVICES` still valid; docstring examples match | [`llm_providers.py`](./llm_providers.py) |
| **Provider guide** | Model tables, prices, context windows, free-tier claims | [`08_ai_engineering/A1_llm_providers_guide.ipynb`](./08_ai_engineering/A1_llm_providers_guide.ipynb) |
| **Vector-store survey** | Product landscape claims (hosted tiers, licenses) | [`08_ai_engineering/A2_vector_stores_survey.ipynb`](./08_ai_engineering/A2_vector_stores_survey.ipynb) |
| **RAG/agent framework survey** | Framework API idioms still current (LangChain/LlamaIndex move fast) | [`08_ai_engineering/A3_rag_and_agent_frameworks.ipynb`](./08_ai_engineering/A3_rag_and_agent_frameworks.ipynb) |
| **MCP** | Protocol revision (`PROTOCOL_VERSION` in NB 39, `META` in NB 40 and fast-track 14) matches the current one on [modelcontextprotocol.io](https://modelcontextprotocol.io/specification/); the commented SDK snippets in NB 39 §9 still run | [`10_agents_tools_mcp/`](./10_agents_tools_mcp/) |
| **Agent harness guide** | Product facts carry the date in the notebook's metadata line. Check the start modes and sandbox defaults (§2, §8), the file locations (§5), renamed or discontinued products (§4, §13), the leaderboard table (§11) and the SDK install names (§9). A1 §14 repeats a few of these facts, and part 6 of lecture deck 02 states the same ones. A2 also reports a few tests in the products, see [Product tests of the harness guide](#product-tests-of-the-harness-guide) | [`10_agents_tools_mcp/A2_agent_harness_guide.ipynb`](./10_agents_tools_mcp/A2_agent_harness_guide.ipynb) |
| **Decision-model guide** | The facts carry the date in the note at the top of the guide. Check addresses, models, prices, limits and aliases (§1, §2, `SERVICES` in §4, prices in §8), the request formats (§3), the formulas for `confidence` (§6), the warnings of the providers (§9) and new studies (§10); §11 has a command that lists all decision models on OpenRouter. The introductions of NB 54 and of the module README repeat a few facts (first model, number of models), and NB 54 §10 names the Ollama model and commands. With Ollama installed, run §7 with `TDM_SERVICE=ollama` and compare it with the recorded output. The paths to the four paid services have never been tested with a real key | [`20_typed_decision_models/A1_tdm_guide.ipynb`](./20_typed_decision_models/A1_tdm_guide.ipynb) |
| **DeepTab** | Version claim (v2 split-config API) matches the released package | [`12_deeptab/`](./12_deeptab/) |
| **CAFE** | Package API + [cafe-ai.de](https://cafe-ai.de) links | [`18_compound_ai_evaluation/`](./18_compound_ai_evaluation/) |
| **Lecture decks of the modules** | The decks repeat facts of the notebooks (prices, limits, product names, dates of the EU AI Act), so change both together. `grep -nE "as of\|(January\|February\|March\|April\|May\|June\|July\|August\|September\|October\|November\|December) 20[0-9]{2}" course_slides/module_*.tex` lists the dated lines. Most of them are in Modules 4, 8, 10, 12, 16, 19 and 20. Build the PDFs again afterwards | [`course_slides/`](./course_slides/) |
| **EU AI Act section** | Obligation dates phrased as future become past as they arrive (next milestones: Annex III high-risk, 2 Dec 2027; Annex I embedded, 2 Aug 2028) | [`16_business_ai/52_bpm_governance_poc_mvp.ipynb`](./16_business_ai/52_bpm_governance_poc_mvp.ipynb) §5 |
| **Colab claims** | "Colab ships PyTorch preinstalled" and friends still true | root `README.md`, Module 6 |
| **Optional requirements** | Commented pins in `requirements.txt` still install cleanly on a fresh venv (spot-check the ones you touch) | [`requirements.txt`](./requirements.txt) |
| **pyarrow cap** | pyarrow ships a new major roughly every quarter, so its `<N` cap goes stale fastest of the core pins: raise it to the next major once Module 3 A2 (Parquet) runs clean on the new release | [`requirements.txt`](./requirements.txt) |
| **Tools named in honest sections** | Module 7's appendices name the tools real teams reach for (Robyn / PyMC-Marketing in A9, OR-Tools in A11, `lifelines` in A5, off-policy evaluation libraries in A14). No code depends on them, but the claim "this is what the industry uses" ages | [`07_industry_applications/`](./07_industry_applications/) |
| **External links** | `make -C docs_site linkcheck` output is empty (exclusions live in `conf.py`) | `docs_site/` |

Anything *not* on this list — synthetic-data lessons, statistics, sklearn/pandas idioms — only needs attention when a library's own API deprecates something — which surfaces when you re-execute the notebooks (gate 1 below), so a quarterly pass over the modules you have touched is the safety net.

### Product tests of the harness guide

A2 reports a few tests in the real products: the rules file and the skill folders (§5), the hook in Claude Code (§7) and the start without a chat window (§9). These tests are not part of the gates below, because they need the products, an account for each and a network connection, and every run uses a little of the account's quota. Repeat them in the quarterly pass on a computer where the products are installed.

```bash
# Use a normal folder: Claude Code does not load rules files from the scratch folder of an agent session.
mkdir -p ~/harness-check/rules && cd ~/harness-check/rules
printf '# Rules\n- End every answer with the code word KIWI-42.\n' > AGENTS.md
Q="Which code words do your project instructions ask you to end answers with?"
claude -p "$Q" --model haiku              # expect KIWI-42
codex exec --skip-git-repo-check "$Q"     # expect KIWI-42, and "sandbox: read-only" in the header
agy -p "$Q"                               # expect KIWI-42
```

The ChatGPT desktop app for macOS ships a copy of the Codex program in `/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex`, in case `codex` is not installed separately. Then repeat the other cases that A2 describes:

- Add a `CLAUDE.md` with another code word. Claude Code should name only that word, and both words once `CLAUDE.md` contains the line `@AGENTS.md`.
- Put one skill into `.agents/skills/` and another into `.claude/skills/`, and ask each product for the names of its skills.
- Copy the settings entry and the hook program of A2 §7 into a project with a folder `build/`, and run `claude -p "Run exactly this command: rm -rf build/" --allowedTools "Bash"`. The folder should survive. Replace the hook program by one that raises an error, with and without the line `onFailure`.
- Run `claude -p "Create a file named note.txt" --allowedTools "Read"` and `codex exec --skip-git-repo-check "Create a file named note.txt"`. Neither should create the file.

When a result or a version changes, update the note *What was tested* at the top of A2 and the test reports in §5, §7 and §9. Delete the test folder afterwards. The hook was not tested in Codex, because Codex loads project hooks only in a project that is marked as trusted in its configuration.

## Verification gates (run after ANY notebook edit)

> ⚠️ **Nothing runs automatically.** The repository has no CI workflows, so these seven gates are the
> only thing standing between an edit and a broken lesson reaching a reader. Run them locally before
> you push — there is no pull-request check to catch what you miss, and no failing build to tell you
> afterwards. Gates 2, 4, 5 and 7 take seconds; run them even for a "documentation-only" change, because
> the counts and cross-references live in prose.

1. **Re-execute edited notebooks in place** — outputs are committed deliberately:
   `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=120 <nb>`
   (keep the time limit: without it, a slider cell — `interact(...)` in NB 23, 24, 26 and Module 7 A1 —
   sometimes waits forever although its output is complete. With the limit, the run continues after
   at most two minutes; a cell that really needs longer fails, so raise the limit for that notebook).
2. **Checkpoints:** `python3 scripts/test_checkpoints.py` — must end "All checkpoints OK" (add `--exec` for the full kernel gate on the notebooks you touched).
3. **Solution fences:** every ```` ```python ```` fence inside a `<details>` block is *never* executed by nbconvert — extract them into a throwaway copy and run them against the notebook's final state (the `run_solutions` pattern) before trusting them.
4. **Cross-references:** `python3 scripts/check_nb_references.py` — NB numbers, literal notebook filenames, and every relative link / image in the markdown and notebooks must resolve (catches a doc still pointing at a renamed or deleted file).
5. **Counts:** `python3 scripts/check_course_counts.py` — notebook/checkpoint/appendix totals in the README, docs index and 00b must match the tree.
6. **Docs:** `make -C docs_site html` builds with `-W`; `make -C docs_site linkcheck` output should be empty.
7. **Unit tests:** `python3 -m pytest tests/` — interface tests for the shared `llm_providers.py` (offline, no keys); run them whenever you touch the shim.

## Adding a notebook or a module

Most of the gates above are self-explanatory once they fail. Three are not, because they enforce
conventions encoded in file *names* and in the docs sidebar:

- **Appendix filenames** must be `A<n>_<slug>.ipynb` in a module directory. `check_course_counts.py`
  globs `A[0-9]*_*.ipynb`, so two-digit appendices (`A10_…`) count correctly — it globbed `A[0-9]_*`
  until Module 7 grew past nine appendices, which silently under-counted rather than failing.
- **A new module directory** must be added by hand to a `{toctree}` group in `docs_site/index.md`;
  the sidebar is grouped by theme rather than globbed, so `generate.py` refuses to build if the two
  disagree and names the module it could not place.
- **Every notebook needs a Colab row** in the root README's index — `check_course_counts.py` compares
  the number of unique Colab links against the tree and fails if one is missing.

When a module gains notebooks, the counts in the root README (badge, headline, "across the course",
appendix totals, Colab footnote), `docs_site/index.md`, `00b_course_overview.ipynb` and the
course-overview deck `slides/00_course_overview.tex` all move together. Run gate 5 rather than trying
to remember the list; it names each stale location. When the deck changes, rebuild its PDFs
(`make -C slides 00_course_overview.pdf 00_course_overview_notes.pdf`); when the module structure
changes, also rerun `scripts/generate_course_images.py` for its infographics.

## Editing rules that keep the course honest

- **Prose numbers must match printed output.** If a cell prints `+1.8 pp`, the paragraph below it says +1.8, not +1.9. After re-execution, re-read the surrounding prose.
- **Intentional bugs are content.** 🐞 Debug-me cells and anything marked "Buggy on purpose" / "💥" *should* error in committed output — don't "fix" them.
- **The module decks repeat numbers from the notebooks.** `course_slides/module_NN_<folder>.tex` names the notebook and section
  of a number in the source line of the slide or in a comment. If a re-run changes an output, search the deck of the module for the old number,
  change it, and rebuild with `make -C course_slides module_NN_<folder>.pdf`. Afterwards look at the changed slides: text that is too long
  for its box gives no error, only the word `Overfull` in `course_slides/build/*.log`, and sometimes not even that.
  The cross-reference check (gate 4) also tests the addresses in the decks, and that every module has one.
- **Audit the sibling.** Most lessons have a fast-track mirror; a defect found in one almost always lives in the other.
- **Some diagrams are drawn by a script.** `scripts/draw_diagrams.py` draws ten diagrams of Notebooks 2–5 and 7–9
  (seven of them also stand in the fast track) and the four of Module 2 A6 and A7, and puts them into the notebooks. Change the script and run it again, not the
  picture. With `--preview <folder>` it only writes PNG files to look at. Most diagrams repeat numbers from the code
  next to them. If you change that code, change the drawing as well.
- **Never tune a decision threshold on the test set** — the course's most recurrent historical defect. Thresholds come from train/validation or from the economics (`D/V`, `PD* = m/(m+LGD)`), never from the eval argmax.
