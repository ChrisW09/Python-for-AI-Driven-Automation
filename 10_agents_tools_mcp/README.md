# Module 10 — Agents, Tools & MCP

> 🧭  [◀ Building AI POCs](../09_building_ai_pocs/)  ·  [🏠 Course home](../README.md)  ·  [NLP ▶](../11_nlp/)

> 🎓  **Lecture slides:** [Agents, Tools and MCP](../course_slides/module_10_agents_tools_mcp.pdf). They introduce the topic in class: one idea per slide, with the details in a linked appendix. The material below then goes deeper.

**Goal:** Go from "an LLM that calls a tool" (Module 8, NB 30) to production-grade **agentic systems** — reliable agent loops, hardened tools, the **Model Context Protocol (MCP)**, and multi-agent orchestration. By the end you can design, build, and evaluate an agent that discovers its tools over a standard protocol and works in Claude Desktop, Claude Code, or your own app. Two optional appendices then turn to the **agent harness**, the program that products such as Claude Code, Codex and Antigravity build around the loop: A1 builds one in plain Python, and A2 is a guide to the harnesses of Anthropic, OpenAI, Google and others.

**Estimated time:** 6–8 hours for the four lessons, plus about 4 hours for the two optional appendices.

**Prerequisites:** Module 8 (AI Engineering — especially NB 30 tools & agents), Modules 1–2 (functions, dicts, JSON). A real LLM is **not** required — every notebook runs 100% offline.

```
                        ┌──────────────────────────────────────┐
                        │   the agent control loop (NB 30)     │
                        └──────────────────┬───────────────────┘
                                           │
        ┌──────────────────┬───────────────┴───────┬──────────────────────┐
        ▼                  ▼                       ▼                      ▼
     NB 37              NB 38                   NB 39                  NB 40
   agent              robust tools          Model Context         multi-agent
   architectures      (schemas, valid-      Protocol (MCP):       systems +
   (ReAct, planning,  ation, approval,      host/client/server,   orchestrator,
   reflection,        parallel, idem-       JSON-RPC, tools/      routing, the
   memory)            potency)              resources/prompts     MCP capstone
        └──────────────────┴───────────────┬───────┴──────────────────────┘
                                           ▼
                 A1 + A2 (optional): the agent harness, the program around
                 the loop. A1 builds one, A2 is a guide to the products.
```

One running example carries the whole module: an **AI support copilot** for a SaaS team. NB 37 gives it a brain (a bounded agent loop), NB 38 hardens its tools, NB 39 serves those tools over MCP, and NB 40 grows it into an orchestrated team of specialists — the module's finished artifact.

## Notebooks at a glance

| # | Notebook | ⏱ Time | Difficulty | What you'll build |
|---|---|---|---|---|
| 37 | `37_agent_architectures.ipynb` | 70–90 min | Intermediate → Advanced | A ReAct agent with planning, reflection & memory — plus the failure-mode guardrails |
| 38 | `38_designing_robust_tools.ipynb` | 70–90 min | Intermediate → Advanced | A `ToolRegistry` with JSON-Schema validation, structured errors, an approval gate & parallel calls |
| 39 | `39_model_context_protocol.ipynb` | 80–100 min | Advanced | A working MCP server **and** client from scratch (JSON-RPC 2.0; tools, resources, prompts) |
| 40 | `40_multi_agent_systems.ipynb` | 80–100 min | Advanced | An orchestrator + specialist agents, evaluated end-to-end — the MCP-backed support copilot capstone |

## Optional appendices at a glance

| Appendix | Notebook | ⏱ Time | Focus |
|---|---|---|---|
| A1 | `A1_agent_harnesses.ipynb` | ~2 h 30 m | Build an agent harness in plain Python: the five-step loop, a fence around the tools, permission modes, context layers with an `AGENTS.md` rules file, skills on demand, compaction, helper agents, memory, hooks and sensors, the trace and the bill, and an experiment that changes only the harness |
| A2 | `A2_agent_harness_guide.ipynb` | 60–90 min | The products as of December 2026: Claude Code (Anthropic), Codex (OpenAI) and Antigravity (Google) side by side, then GitHub Copilot, Grok Build, OpenCode, Pi and others, file locations, open standards, permission modes and sandboxes, SDKs and hosted harnesses, the evidence, security, and how to choose |

## Notebook guides

### 37 · Agent Architectures: Loops, Planning & Reflection — `37_agent_architectures.ipynb`

Notebook 30 introduced the **call → execute → return** loop; this lesson goes professional. The mental model for the whole module: *an agent is an LLM sitting inside a `while`-loop with a memory and a budget* — the clever model isn't the architecture, the loop around it is. You build the support copilot's brain against a tiny in-memory world (channel-level CSAT scores plus a calculator) and a deterministic `policy()` stand-in that makes the same kind of decisions a real model would, so every run is reproducible.

Concretely you implement four escalating architectures — `react_agent()` (Thought → Action → Observation), `plan_and_execute()` (decompose first, act second), `reflexive_agent()` (a critic that triggers a retry), and `agent_with_memory()` (scratchpad + episodic cache) — then map each common failure mode (loops, hallucinated tools, runaway cost, an overfull context) to its guardrail. Section 7 also counts what a growing scratchpad costs and introduces **context engineering**. Section 9 shows the complete loop with a real Anthropic model.

**Learning objectives:**
- Explain the **agent control loop** and why every agent needs a *budget*.
- Implement the **ReAct** pattern: interleaved Thought → Action → Observation.
- Add a **planner** that decomposes a task before acting.
- Add a **reflection** step that critiques an answer and retries on failure.
- Give an agent **memory** (scratchpad + episodic) and know when each matters.
- Name the common **failure modes** (loops, hallucinated tools, runaway cost) and the guardrail for each.

**Sections:**
1. The agent control loop in one picture
2. Setup — a tiny world the agent can act in
3. The "brain": a deterministic policy stand-in
4. ReAct: interleave Thought → Action → Observation
5. Planning: decompose *before* acting
6. Reflection: critique, then retry
7. Memory: scratchpad vs episodic
8. Failure modes & the guardrail for each
9. Going live — the real-provider sketch

**Practice:** 4 ✋ quick exercises · 4 🧪 practice exercises (⭐–⭐⭐, incl. a Debug me 🐞) · 4 🧠 stretch exercises (⭐⭐⭐) · 🎁 bonus mini-project: a self-describing agent

**Files/datasets:** none — all data is in-memory; the "brain" is an offline deterministic stand-in, no API key needed (real `anthropic` client shown as a commented reference).

### 38 · Designing Robust Tools — `38_designing_robust_tools.ipynb`

An agent is only as good as its tools. The copilot gains one consequential new tool — `estimate_refund(order_id, pct)`, a tool that is about **money** (here it only calculates the amount) — and it becomes the stress test for the whole lesson: what happens when the model sends `pct: "fifty"`, forgets `order_id`, or asks for `pct: 9999`? Mental model: *the schema is the contract you advertise; the validator is the bouncer at the door* — every argument the model sends is untrusted input.

You build the full defensive stack: a `Tool` dataclass (name, description, JSON-Schema parameters, function), a dependency-free `validate_args()` covering missing fields / wrong types / enums / ranges, a consistent `ok()`/`err()` result envelope via `safe_call()`, and a `ToolRegistry` that validates, dispatches, and logs every call. On top come tool selection among many, a human-in-the-loop approval gate (`gated_call()` with pluggable approvers), parallel calls (`call_many()`), and output bounding. Section 9 turns to the results: a customer ticket with a hidden instruction makes the copilot pay a refund (**prompt injection**), and a small `GuardedSession` stops it. The patterns map 1:1 onto OpenAI/Anthropic function-calling and onto MCP tools (NB 39).

**Learning objectives:**
- Describe a tool with a **JSON-Schema** the model can read.
- **Validate** arguments before executing — types, required fields, enums, ranges.
- Return **structured results and errors** (never raw exceptions) in a consistent envelope.
- Build a **ToolRegistry** that validates, dispatches, and logs every call.
- Add a **human-in-the-loop approval gate** for sensitive tools.
- Run independent tools **in parallel** and bound output size.
- Explain **prompt injection** through tool results, and limit the damage it can do.

**Sections:**
1. Anatomy of a tool
2. Validate arguments *before* running
3. A consistent result envelope
4. A ToolRegistry: validate, dispatch, log
5. Tool selection among many
6. Approval gate: human-in-the-loop for dangerous tools
7. Parallel tool calls
8. Bound the output
9. Tool *results* are untrusted too — prompt injection

**Practice:** 4 ✋ quick exercises · 4 🧪 practice exercises (⭐–⭐⭐, incl. a Debug me 🐞) · 4 🧠 stretch exercises (⭐⭐⭐: idempotency keys, retry with backoff, timeouts, schema-driven coercion) · 🎁 bonus mini-project: a hardened tool call

**Files/datasets:** none — everything runs offline on in-memory data, no API key needed.

### 39 · The Model Context Protocol (MCP) — `39_model_context_protocol.ipynb`

Every framework wires tools *differently* — an OpenAI tool, a LangChain tool, and a Claude tool are described in three incompatible ways. **MCP**, open-sourced by Anthropic in late 2024 and now run by the Linux Foundation's Agentic AI Foundation, is the single open standard that fixes this: write one MCP **server** and it works in Claude Desktop, Claude Code, and any other MCP host. Mental model: *MCP is a USB-C port for AI* — it turns M×N bespoke glue into M+N standard plugs, and the plug is just two messages: "what can you do?" (discover) and "do this now" (invoke).

This notebook builds a **working MCP server and client from scratch, in process**, speaking the real protocol — JSON-RPC 2.0, the method names (`server/discover` → `tools/list` → `tools/call` → …) and message shapes of the current 2026-07-28 revision — so the official SDK holds no surprises. You populate a **"support-ops" server** (`get_csat`, `count_tickets`, a tickets resource, a triage prompt), connect `MCPClient` over an `InProcessTransport`, and finish with `mcp_agent()`: an agent that discovers and calls tools it never hard-coded. Section 9 maps everything onto the real `mcp` SDK (`MCPServer`, `Client`) and the Claude Desktop / Claude Code host config, and translates what older tutorials show. Section 10 covers which servers to trust.

**Learning objectives:**
- Explain MCP's **host / client / server** architecture and when to use it.
- Name the three server **primitives** — **tools**, **resources**, **prompts** — and who controls each.
- Trace the **JSON-RPC** messages: `server/discover` → `tools/list` → `tools/call` → …
- Implement a minimal MCP **server** and **client** and exchange messages over a transport.
- Connect an **agent** to a server so it discovers and calls tools it never hard-coded.
- Map the offline build onto the real **`mcp` SDK** and a **Claude Desktop / Claude Code** config.
- Decide which servers to **trust**, and what to check before you connect one.

**Sections:**
1. Why MCP exists
2. The three primitives — and who controls them
3. The wire protocol: JSON-RPC 2.0
4. A minimal MCP server
5. Populate a server: the "support-ops" server
6. The transport + client
7. The full tour — discover, then use
8. Connect an agent to the MCP server
9. The real thing — `mcp` SDK & Claude hosts
10. Before you connect a server — trust

**Practice:** 4 ✋ quick exercises · 4 🧪 practice exercises (⭐–⭐⭐, incl. a Debug me 🐞) · 4 🧠 stretch exercises (⭐⭐⭐: unknown-method errors, a logging transport, a two-server router, resource templates) · 🎁 bonus mini-project: a capability report

**Files/datasets:** none — server data (tickets, CSAT) lives in-memory and the protocol runs in process, no API key needed; the real `mcp` SDK (`pip install "mcp[cli]>=2"`) and host configs appear as commented references.

### 40 · Multi-Agent Systems & Capstone — `40_multi_agent_systems.ipynb`

Some tasks have distinct sub-jobs — analyse, then draft, then check — that are cleaner and more testable when handled by **specialist agents** under an **orchestrator**. Mental model: *a multi-agent system is a team* — the orchestrator is the team lead, the "wiring" is just messages (text or dicts) passed between LLM calls, and you hire a new specialist only when the role is genuinely different. The lesson is honest about cost: it opens with a decision table for when one agent is enough.

The copilot becomes that team: a `Specialist` **analyst** that pulls the numbers, a **writer** that phrases them for a customer, and a **human** to escalate to via `run_with_handoff()`, coordinated by an `Orchestrator` that shares state on a **blackboard**. Section 6 is the module capstone — the analyst calls its tools through a `MiniMCPServer`/`MiniMCPClient` pair, combining NB 37's loop, NB 38's tool discipline, and NB 39's protocol — and Section 7 evaluates the whole system against golden cases. The bonus project ships it all as one `support_assistant(request)` function: the module's finished artifact.

**Learning objectives:**
- Decide **when multiple agents help — and when they're overkill**.
- Build the **orchestrator–worker** pattern with specialist agents.
- Implement **routing** and **handoff** between agents.
- Share state safely via a **blackboard**.
- **Evaluate** a multi-agent system end-to-end.
- Assemble a **capstone**: orchestrator + specialists + tools + an MCP server.

**Sections:**
1. When to use more than one agent
2. A specialist agent
3. A second specialist — the writer
4. The orchestrator
5. Routing & handoff
6. Capstone — an MCP-backed support-operations assistant
7. Evaluating a multi-agent system
8. Going live — the real multi-agent sketch

**Practice:** 4 ✋ quick exercises · 4 🧪 practice exercises (⭐–⭐⭐, incl. a Debug me 🐞) · 4 🧠 stretch exercises (⭐⭐⭐: parallel specialists, budgets, capability-based routing, a blackboard log) · 🎁 bonus mini-project: the full assistant as one function

**Files/datasets:** none — all data is in-memory; specialists use offline deterministic stand-ins, no API key needed (a real-provider sketch closes the notebook).

## Appendix guides

The two appendices add one layer to the module: the **agent harness**. Notebook 37 calls an agent *an LLM inside a `while`-loop with a memory and a budget*. A harness is everything else that a product puts around that loop: the text that the model gets to see, the tools, the permission questions, the fence around the project folder, the rules files, the skills, the memory and the checks. Like the lessons, both appendices run 100% offline.

### A1 · Agent Harnesses: Everything Around the Model — `A1_agent_harnesses.ipynb`

This appendix is written in **full-lesson style**, with the same rhythm and exercise ladder as Notebooks 37–40. It builds a small harness in plain Python for the module's support copilot, which now works on a folder of ticket files. The loop takes about 50 lines, and every further job of a harness is added as a few lines of ordinary code that you can read, test and change. A deterministic stand-in plays the model. It believes what it reads and it can be lazy, so the notebook can show two common failures of real agents and what a harness does against them: a ticket with a planted instruction (prompt injection) and a report that is written after reading half of the files.

The second half measures. You count the tokens of every context layer, calculate what a run costs with and without a prompt cache, and run a small experiment in which the model stays the same and only the harness changes. The last section maps each part of the small harness to its name in Claude Code, Codex and Antigravity.

**Learning objectives:**
- Say what a **harness** is, and tell it apart from a model, an agent SDK, an agent framework and an evaluation harness.
- Trace the **five steps** of the loop: prepare, decide, check, execute, report.
- Build tools that stay inside one folder (a **fence**), and explain why a fence protects better than an instruction.
- Implement **permission rules** (deny, ask, allow) and permission modes.
- Put the **context window** together from layers (instructions, tool descriptions, rules file, skills, notes) and measure each layer in tokens.
- Keep long runs small with **compaction**, **helper agents** and **notes on disk**, and name the price of each.
- Add **checks that always run**, and explain the difference between a rule and a check.
- Read a **trace**, calculate the cost of a run with and without a prompt cache, and compare harnesses in a small experiment.

**Sections:**
1. What a harness is
2. Setup: a project folder for the agent
3. The model: a stand-in that only sees text
4. Job 1: the loop
5. Job 3: tools, and the fence around them
6. Job 4: protection, or who says yes?
7. Job 2: context, or what the model sees
8. Job 6: extensions, or knowledge on demand
9. Long runs: compaction and helper agents
10. Job 5: memory, or notes that survive the session
11. Checks that always run: hooks and sensors
12. The trace and the bill
13. Does the harness matter? A small experiment
14. From the small harness to the real ones

**Practice:** 7 ✋ quick exercises · 4 🧪 practice exercises (⭐–⭐⭐, incl. a Debug me 🐞) · 4 🧠 stretch exercises (⭐⭐⭐: a second model as the reviewer, checkpoints and rewind, a hook as a separate program, the Rule of Two) · 🎁 bonus mini-project: your own harness, with a harness card

**Files/datasets:** none. The notebook creates its ticket files in a temporary folder and needs only the Python standard library. Commands and SDK code of the real products appear as commented reference.

### A2 · A Guide to Agent Harnesses: Anthropic, OpenAI, Google and Others — `A2_agent_harness_guide.ipynb`

A **reference-style** guide to the real harnesses, dated December 2026, with a source for every product fact. It first sorts the names (provider, model family, chat app, harness), then compares **Claude Code**, **Codex** and **Antigravity** along the same rows and describes each in detail. A second table covers the harnesses of other makers: **GitHub Copilot**, **Grok Build** (called Cursor until November 2026), **OpenCode**, **Pi**, **Kiro**, **Devin Desktop**, **Goose** and **OpenHands**, with a note on personal assistants such as OpenClaw.

The rest of the guide is organised by the parts that A1 built: where each product keeps rules, skills, subagents, hooks and MCP servers, the open standards (AGENTS.md, Agent Skills, MCP, A2A, ACP) and the foundation that governs them, permission modes and sandboxes, and the difference between a harness, an agent SDK, an agent framework and a hosted harness. It closes with the evidence on how much a harness matters, the security incidents of 2026, a timeline of what changed in 2026, and a method for choosing a harness. Four cells do real work offline: a project that several harnesses can read, a validator for the skill format, a hook in the format of Claude Code that runs as a separate program, and a cost comparison for a trial of two harnesses. The rules file, the skill folders, the hook and the start without a chat window were also tested in the products on 25 December 2026, and the guide reports the results in §5, §7 and §9.

**Sections:**
1. Sort the names first
2. The three big harnesses side by side
3. The three providers in detail
4. Other harnesses that matter
5. The same building blocks, different addresses
6. The open standards
7. Hooks in the format of a real product
8. Permission modes and sandboxes
9. Harness, SDK, framework or hosted harness?
10. Harnesses for office work
11. How good are they? Reading the evidence
12. Security: what goes wrong
13. What changed in 2026
14. How to choose, and how to start

**Practice:** 3 ✋ quick exercises · 2 🧪 exercises (test a hook like a program, audit a project before the agent starts)

**Keep in mind:** product names, start modes and file locations change within months. The guide marks the date of its facts, and `MAINTENANCE.md` lists it in the quarterly currency pass. Part 6 of the lecture deck *LLMs, RAG & Agentic AI* in [`course_slides/`](../course_slides/) teaches the same material with one idea per slide.

## How these notebooks work

Every notebook runs **100% offline** — the agent "brain", every tool call, and every MCP message use deterministic stand-ins, so no API key or install is needed, and each lesson marks exactly where a real provider (`anthropic`, `openai`, the `mcp` SDK) drops in. Each notebook opens with a Colab badge and a metadata line (estimated time & difficulty), then follows the course rhythm: short sections punctuated by ✋ **Quick exercise (~2 min)** checkpoints with collapsible solutions, followed by 🧪 practice exercises (⭐-rated, always including a "Debug me 🐞"), 🧠 stretch exercises, a 🎁 bonus mini-project, key takeaways, and a self-assessment. The module builds directly on Modules 8–9 — especially NB 30's tool-calling loop — and all four lessons develop the same AI support copilot, so each pattern lands on one concrete system.

## Where next

Turn the capstone into a real MCP server with the `mcp` SDK (NB 39 §9) and register it with **Claude Desktop** (`claude_desktop_config.json`) or **Claude Code** (`claude mcp add`). To see what such products add around the agent loop, work through appendix [A1](./A1_agent_harnesses.ipynb) and keep [A2](./A2_agent_harness_guide.ipynb) as a reference. Then carry on to [Module 11 — NLP](../11_nlp/).

---

📝 **Finished this module?** Test yourself with the [Module 10 quiz](../quizzes/quiz_10_agents_tools_mcp.ipynb) — five questions, ~10 minutes.
