# Garden Plot Blueprint & Guidance

> Language-agnostic template and guide for new projects (`Plot` as the base, `Bed`/`Pot` as slimmed-down variants, `Field` growing organically out of a `Plot`) and migrating existing repos — derived from `t3code`, first-principles analysis, and real-world migration experience.

**Golden rule:** *Every convention should live as an executable check, script, or default in the repo (**Mulch**). Anything that exists only as prose will not be enforced and will rot.*

**Language rule:** *All repository documentation, templates, `AGENTS.md`, and code comments are written in **English** so every project stays internationally usable and fork-friendly.*

---

## Optional owner profile

Plot uses neutral community policies. During bootstrap read the local
`.agents/skills/garden-profile/SKILL.md` in Garden if present. Resolve
`{{...}}` examples from the project brief or profile. Omit umbrella links unless the destination serves project users.
Use the local profile for stack choices. Keep host build tools separate from application dependencies. Confirm an actual private reporting route before publication.
Preserve existing licenses and attribution during migrations.

---

## 1. The 9 Core Areas (How `t3code` Solves Them → Generalized for the Garden)

### 1.1 Repo Structure, Scale & Boundaries

Record scale, maturity and [maintenance](../GLOSSARY.md#maintenance) separately.
A Field does not set the maintenance state of its members. Check the directory tree
under `plots/field/` before cloning a repository that may already exist.
Keep optional maintenance notes in `.local/TRACKER.md`.
**Key questions:**
- What scale is this project?
- Where do code, docs, scripts, infra, agent skills, and generated files live cleanly separated?
- What explicitly does *not* belong in the repo?

**Garden scaling model (one base, no template sprawl):**
- **`garden` & `plot`** are templates for workspaces and individual products respectively.
- **`Plot`** is the standard base.
- **`Bed`** and **`Pot`** are intentional **slimmed-down variants** of the same `Plot` base (same conventions, fewer files — no separate template).
- **`Field`** (monorepo / multi-surface / platform) starts as a `Plot` and **grows organically** into `apps/` + `packages/`.

**How `t3code` does it:**
- Clean separation: `apps/` (deployable surfaces), `packages/` (shared contracts, runtime, adapters), `scripts/` (repo automation, tested itself), `infra/`, `evals/`, `.repos/` (read-only reference repos, never imported).
- Agent skills live in `.agents/skills/`; `.claude/skills` is a symlink (`../.agents/skills`) → zero duplication.
- Strict hygiene: no implementation plans, research notes, scratch files, or PR screenshots committed to the repo (track work in issues/PRs; keep scratch outside the worktree).

**Generalized for the `garden` (Standard `Plot`):**
```text
.
├── AGENTS.md                   # Single source of truth for agents (Soil)
├── CLAUDE.md                   # Contains only: @AGENTS.md
├── README.md                   # No-fluff hero & 2-command quickstart
├── CONTRIBUTING.md             # Scope, PR rules, verification bar
├── CODE_OF_CONDUCT.md          # Community standard ({{LEGAL_EMAIL}} / {{INFO_EMAIL}})
├── SECURITY.md                 # Threat model & reporting ({{SECURITY_EMAIL}})
├── ACCESSIBILITY.md            # Short, honest a11y statement ({{INFO_EMAIL}})
├── LICENSE                     # License
├── t3.json                     # Worktree setup & dev runner for T3 Code
├── .env.example                # Documented defaults / public IDs only (no secrets)
├── .editorconfig               # Repo-wide editor defaults
├── assets/
│   └── icon.png                # Project icon (80x80 in README hero)
├── .agents/
│   └── skills/                 # Project-specific agent skills
├── .claude/
│   └── skills -> ../.agents/skills
├── .github/
│   ├── readme/hero.webp        # Optional: clean hero image, transparent background
│   ├── pull_request_template.md
│   ├── ISSUE_TEMPLATE/         # bug_report.yml, config.yml
│   ├── dependabot.yml          # Grouped weekly updates (Actions + stack)
│   └── workflows/
├── docs/
│   ├── README.md               # Central docs index
│   ├── internals/              # Numbered: 00_glossary.md, 01_architecture.md, ...
│   ├── operations/             # Numbered: 00_development.md, 01_release.md, ...
│   └── user/                   # Optional: end-user docs (only if end users exist)
├── scripts/                    # Automation & check scripts (idempotent, testable)
└── src/                        # Grows into apps/ + packages/ for a Field
```

*(Anti-**Bolting** rule: a `Pot` or `Bed` uses the same base, but omits anything that has no real job yet — e.g. `docs/user/`, `ACCESSIBILITY.md`, heavy CI.)*

---

### 1.2 Documentation & Knowledge Management (**Soil**)
**Key questions:**
- What belongs in `README.md`, what in `docs/`, what in code, and what only in Git/issues?
- How do we prevent docs from rotting ("prose graveyards")?
- Where do domain language (glossary) and architectural decisions (the *why*) live?

**How `t3code` does it:**
- **Strict 3-pillar split under `docs/`** with `docs/README.md` as the index:
  1. `docs/user/` — End-user perspective in the product's voice, no implementation details.
  2. `docs/internals/` — **Numbered in reading order** (`00_glossary.md`, `01_architecture.md`, ...). Holds only architectural decisions + reasons, cross-component constraints, and traps you cannot easily infer from source.
  3. `docs/operations/` — **Numbered runbooks** (`00_development.md`, `01_devcontainer.md`, `03_release.md`, `04_observability.md`).
- **Anti-drift rules (explicitly stated in `AGENTS.md`):**
  - *Agents can read code.* Never enumerate fields, constants, migration numbers, file catalogs, or narrate control flow in docs.
  - When behavior changes, **rewrite or delete** the affected text — never append PR summaries.
  - Local *why* belongs in a short nearby code comment (1–4 lines max); cross-cutting *why* goes in `docs/internals/` linking to source instead of copying it.

**Generalized for the `garden`:**
- Every `Plot` starts with exactly **3 core docs** (all in English):
  1. `docs/internals/00_glossary.md` (shared vocabulary for humans & agents)
  2. `docs/internals/01_architecture.md` (boundaries, data flow, key decisions)
  3. `docs/operations/00_development.md` (first checkout, local dev, checks, troubleshooting)
- Add more numbered docs only when there is a durable reason the code alone cannot carry.

---

### 1.3 Agent & AI Readiness
**Key questions:**
- Is there a single, concise, maintained entry file for agents?
- Can an agent build, test, and deterministically verify its own changes without asking?
- How do we keep agent context from silently bloating?

**How `t3code` does it:**
- `AGENTS.md` as the single source of truth; `CLAUDE.md` contains only `@AGENTS.md`.
- **Structure of `AGENTS.md`:**
  1. *Product essence & non-negotiables* (3–4 core values + a short personal taste note)
  2. *Terminology* + link to `00_glossary.md`
  3. *"The N ways to hurt yourself"* (hard footguns: e.g. never `pkill -f`, never touch live user DBs, never bake in dev origins)
  4. *"Hit every surface" checklist* (what must be checked before calling work done)
  5. *Dev servers, worktree setup & test data*
  6. *Verifying* (exact commands: fast local check vs. full CI)
  7. *Routing table ("Read first")*: area → matching `docs/internals/` file (link, don't duplicate)
  8. *Taste / design principles* (concise; include an escape hatch: "If a rule fights the task, say so loudly")
- **Context-budget gate in CI** (`.github/workflows/agent-context-budget.yml`): blocks PRs that grow agent context without an explicit opt-in label.
- **Evals (`evals/`):** for model-facing text (prompts, tool schemas, skills), run real regression evals imported directly from source.

**Generalized for the `garden`:**
- Keep `AGENTS.md` lean (target: **< 200 lines**); push details into `docs/` and route via table.
- Optional CI check on max lines/bytes of `AGENTS.md`.
- Turn every real agent/dev mistake into **Compost**: either an automated lint/check or a 2-line entry under "Ways to hurt yourself".

---

### 1.4 DevEx, Onboarding & Worktree Parity
**Key questions:**
- How fast is `git clone` to "running locally & tests green"?
- Is the toolchain pinned (no "works on my machine")?
- Does parallel work across multiple Git worktrees run without port/state collisions?

**How `t3code` does it:**
- **2-command start:** install + `dev`. Pinned toolchain (`engines`, `packageManager`, optional devcontainer).
- **Worktree automation via `t3.json`:** defines `Dev` (`stopOnSettle: true`) and `Setup Worktree` (`runOnWorktreeCreate: true`).
- **Isolated dev environments:** worktrees get their own state directory, port offsets, and read-only snapshot seeding instead of live data.
- **Offline/free fakes:** a local `Replay (dev)` provider lets devs and agents test flows without paid API calls.

**Generalized for the `garden`:**
- **One unified task interface** per repo (default to a root `justfile`) with consistent verbs:
  - `setup` (idempotent initial / worktree setup)
  - `dev` (start locally)
  - `check-changed` (fast local gate)
  - `test`, `lint`, `fmt`, `build`, `clean`
- Pinned tool versions (`mise.toml` / `.tool-versions` / `engines` / optional `.devcontainer`).
- `t3.json` in the root for seamless worktree and dev-runner integration.

---

### 1.5 Quality Gates, Testing & CI-Local Parity (**Mulch**)
**Key questions:**
- Which checks are blocking, and do they run identically locally and in CI?
- How do local loops stay fast (seconds) while CI stays thorough?
- How are recurring review findings turned into automated rules?

**How `t3code` does it:**
- **Fast local vs. full CI:** locally before push, run `check-changed` (format, lint, dead-code, affected typechecks & tests). CI owns the full suite.
- **Pre-commit hook:** minimal & fast (staged files only).
- **Rules as code:** custom lint rules (e.g. `no-low-value-comments`), dead-code detection (`knip`), report on unused disable directives.
- **Suppression gate:** every new lint/type suppression requires a reason (`-- <why>`) and forces human review.

**Generalized for the `garden`:**
- **Two-tier gate:**
  1. `check-changed` (local, < 30s): format, lint, typecheck & tests on changed areas.
  2. `check-all` (CI): full suite + build + dead-code + dependency/secret scan.
- CI calls the exact same task commands as local developers.
- Rule: if the same review comment appears twice, encode it as a lint rule, test, or script.

---

### 1.6 Config, Secrets & Environments
**Key questions:**
- How are code, defaults, and runtime secrets separated?
- Does invalid configuration fail fast on startup?
- Can you develop locally without real production secrets?

**How `t3code` does it:**
- `.env.example` holds only documented defaults / public IDs, never server-side secrets.
- Local `.env` is gitignored and linked into worktrees by the worktree setup script.
- Clean separation between reusable dev credentials and production data.

**Generalized for the `garden`:**
- Keep `.env.example` current and clearly commented (required vs. optional, where to get values).
- Validate config against an explicit schema at startup (fail fast with clear error messages).
- Enable secret scanning in CI; support local development via fakes/seed data.

---

### 1.7 Release, Operations & Governance
**Key questions:**
- How are releases shipped, how do we verify production health, and where is the runbook?
- What makes a good commit and PR?
- How are security and community standards handled?

**How `t3code` does it:**
- `docs/operations/03_release.md` & `04_observability.md` as concise runbooks.
- Conventional commits in plain language (`fix(scope): ...`).
- `.github/pull_request_template.md` with 4 clear sections: **Problem**, **Change**, **Scope**, **Verification** ("tests pass" alone is not evidence; UI changes need before/after visuals uploaded to the PR, never committed).
- `CONTRIBUTING.md` states scope bluntly (including what is *not* accepted) and "one problem per PR".
- `SECURITY.md` defines a real threat model (including explicit exclusions for dev-mode features).

**Generalized for the `garden` (100% GitHub Community & Security Baseline):**
- **Community files in the repo (all in English):**
  - `LICENSE`, `README.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` (`{{LEGAL_EMAIL}}` / `{{INFO_EMAIL}}`), `SECURITY.md` (`{{SECURITY_EMAIL}}` + GitHub Private Vulnerability Reporting), `ACCESSIBILITY.md` (short & honest — e.g. "no dedicated accessibility pass yet; may be revisited later", contact `{{INFO_EMAIL}}`).
  - `.github/pull_request_template.md` (4 sections) + `.github/ISSUE_TEMPLATE/` (`bug_report.yml`, `config.yml`).
  - `.github/dependabot.yml` (grouped weekly updates for `github-actions` + the project's package ecosystem).
- **GitHub repo settings baseline (enabled by default on public repos):**
  - Dependency Graph, Dependabot Alerts, Dependabot Security Updates, Secret Scanning + Push Protection, Private Vulnerability Reporting.
- Document release & rollback steps in `docs/operations/` from the first deployment onward.

---

### 1.8 Brand, README Standard & Voice

#### The "No-Fluff" README Standard (inspired by `t3code`)
- **No badge walls** (`shields.io` clutter), **no emoji spam**, no stock graphics.
- **Centered hero block:**
  1. App/project icon (`80×80`, optionally linked to the product)
  2. `<h1 align="center">{{PROJECT_NAME}}</h1>` *(GitHub automatically renders the subtle divider line beneath it)*
  3. Centered **one-liner** (one crisp sentence on what it does)
  4. Centered **link bar** separated by `·` — primary CTA **bold** (`Open App` / `Download` · `Docs` · `Support`)
  5. **Clean hero image** (`./.github/readme/hero.webp`, transparent background, no marketing frame — just the real app; omit for CLI/libraries unless it genuinely adds clarity)

**Copyable README hero template (with variables):**
```html
<p align="center">
  <img src="./assets/icon.png" width="80" height="80" alt="{{PROJECT_NAME}} icon" />
</p>

<h1 align="center">{{PROJECT_NAME}}</h1>

<p align="center">{{ONE_LINER}}</p>

<p align="center">
  <a href="{{PROJECT_URL}}"><strong>Open App</strong></a> ·
  <a href="./docs/README.md">Docs</a> ·
  <a href="{{DISCORD_URL}}">Discord</a>
</p>

<p align="center">
  <a href="{{PROJECT_URL}}">
    <img src="./.github/readme/hero.webp" width="100%" alt="{{HERO_ALT}}" />
  </a>
</p>
```

**README body rhythm (target ~100–130 lines):**
1. **2–3 sentence intro** (concrete problem + value, zero buzzwords)
2. **`## What you get`** — 5–7 crisp `**Bold core.** One sentence.` bullets
3. **`## Install` / `## Quickstart`** — copy-paste ready
4. **`## Documentation`** — 4–6 key links + `[All docs](./docs/README.md)`
5. **`## Contributing`** — 2–3 sentences + links to `CONTRIBUTING.md` & Discord
6. **`## License`** — brief and explicit

#### Writing Style ("Human Voice, Anti-Slop")
- **Direct & opinionated:** write like an engineer, not a PR department or generic LLM. Short sentences, active verbs, clear stance.
- **Deliberate personal touch:** 1–2 spots with real voice — e.g. a short *"A note from the maintainer"* in `AGENTS.md` or blunt scope boundaries in `CONTRIBUTING.md`.
- **Readability over completeness:** 80 clear lines someone actually reads beat 400 lines nobody opens.

#### Optional umbrella branding
- **Project level (own identity):** own name, icon (`assets/icon.png`), hero image (`.github/readme/hero.webp`), repo (under `{{GITHUB_ORG}}` for hub/shared projects or `{{GITHUB_PERSONAL}}` for personal projects).
- **Umbrella level (shared frame):** one central Discord (`{{DISCORD_URL}}`), shared home (`{{HUB_URL}}`), consistent README & docs structure.

---

### 1.9 Software Factory (`garden` & `plot` Template Repository)
**Factory repositories:**
- **`garden`** provides the workspace layout. Private instances keep the same layout with curated notes under `plots/context/`.
- **`plot`** (formerly `plot-template`, configured as a GitHub **Template Repository**): the reusable base repo with neutral defaults.
- **`gardener`** is an optional PR maintenance service. See [the design](gardener.md).

**3-layer architecture for `plot`:**
1. **Layer 0 — Universal Plot (language-agnostic):** `AGENTS.md` skeleton, `CLAUDE.md`, `docs/` structure, `README.md` hero skeleton, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `ACCESSIBILITY.md`, `.github/` (PR template, issue templates, `dependabot.yml`), `t3.json`, `.editorconfig`, `.agents/skills/`.
2. **Layer 1 — Stack adapter (e.g. TS, Python, Go, Rust):** pinned toolchain (`mise.toml`), task runner (`justfile`), formatter/linter/dead-code, CI workflow.
3. **Layer 2 — Project instance:** product essence, glossary, architecture, domain-specific footguns & checks.

*(Deliberate decision: **no** `.plot-template.json` inside individual plots — keep project repos free of template-tracking boilerplate.)*

---

## 2. Prompt 1: Bootstrap a New Project (Greenfield)

> Copy this prompt into a fresh thread when starting a new project.

```markdown
We are setting up a new project following our **Garden Plot Blueprint** (`~/code/garden/soil/plot-blueprint.md`).
Focus first on the complete foundation **around the code** (repo structure, docs, agent readiness, DevEx, quality gates, config/secrets, governance, README brand) — clean, minimal, and free of bolting/over-engineering.

### Rules & Umbrella Defaults (replace `{{...}}` variables; swap for custom values if self-hosting)
- **Language:** Write all repository docs, templates, `AGENTS.md`, and code comments in **English**.
- Use the optional local Garden profile. Omit unset branding and never publish unresolved tokens.

### Step 1: Brief clarification (max 7 questions, only what you cannot infer)
Before creating files, ask concisely about:
1. **Scale & lifespan:** `Pot` (small experiment), `Bed` (utility/lib/CLI), `Plot` (full project), or `Field` (monorepo/platform)?
2. **Surfaces / layout:** Single app (`src/`) or monorepo (`apps/` + `packages/`)?
3. **Stack & toolchain:** Language, package manager, preferred task interface (`justfile` by default)?
4. **Environments & hosting:** Local-only, or staging/prod (e.g. `<project>.example.org`)?
5. **External dependencies / secrets:** Databases, APIs, local fakes needed?
6. **Audience:** Maintainer-only (skip `docs/user/`) or external end users?
7. **Branding & repo home:** Which GitHub owner, and should {{STUDIO_NAME}} + Discord be in the README link bar?

### Step 2: Scaffold the repo (after my reply)
Create the foundation sized to the chosen scale (full for `Plot`/`Field`, intentionally slim for `Pot`/`Bed`):
1. **Agent readiness (Soil):**
   - `AGENTS.md` (concise, < 150 lines, direct human voice): product essence & non-negotiables, short taste note, terminology link, "Ways to hurt yourself", "Done" checklist, dev/worktree rules, exact verification commands, routing table to `docs/`.
   - `CLAUDE.md` containing only `@AGENTS.md`.
   - `.agents/skills/` + symlink `.claude/skills -> ../.agents/skills`.
   - `t3.json` with `Dev` and `Setup Worktree` scripts (where useful).
2. **README & documentation (No-fluff hero + 3-pillar model, anti-drift):**
   - `README.md` in the **no-fluff hero format**: centered icon (`80×80`), `<h1 align="center">`, centered one-liner, centered `·` link bar (Docs and relevant support links — no badge walls), optional `.github/readme/hero.webp` with transparent background, followed by intro, `What you get`, `Install/Quickstart`, `Documentation`, `Contributing`, `License`.
   - `docs/README.md` (index).
   - `docs/internals/00_glossary.md` (domain vocabulary).
   - `docs/internals/01_architecture.md` (boundaries, key decisions — no field lists or file catalogs).
   - `docs/operations/00_development.md` (first checkout, local dev, checks).
   - `docs/user/` only if end users exist.
3. **DevEx, hygiene & quality gates (Mulch):**
   - Pinned toolchain config + unified task interface (`setup`, `dev`, `check-changed`, `test`, `lint`, `fmt`, `build`, `clean`).
   - `.editorconfig`, `.gitignore`, `.env.example` (no secrets, clearly commented).
   - Use the Plot workflow with current stable action majors. Keep minimal CI in `.github/workflows/ci.yml` running the exact same task commands as local dev.
   - `.github/pull_request_template.md` (`Problem`, `Change`, `Scope`, `Verification`), `.github/ISSUE_TEMPLATE/` (`bug_report.yml`, `config.yml`), and `.github/dependabot.yml`.
   - Community & security baseline (for public plots): concise `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` (`{{LEGAL_EMAIL}}`), `SECURITY.md` (`{{SECURITY_EMAIL}}`), `ACCESSIBILITY.md` (`{{INFO_EMAIL}}`, short & honest).
   - Do **not** create a `.plot-template.json` in the project.

### Principles
- **YAGNI / no bolting:** No dead boilerplate. Every file must have a clear job on day 1.
- **Checks over prose:** Anything automatable (format, lint, typecheck, tests) lives in the task interface and CI.
- **Anti-drift:** No generated lists, no copy-pasting between `AGENTS.md` and `docs/`. Link instead of duplicating.
- Run the setup/check commands at the end and report the result.
```

---

## 3. Prompt 2: Migrate an Existing Project (Brownfield)

> Copy this prompt into an existing repository (e.g. from `~/code/garden/plots/_draft/`) to migrate it incrementally and safely.

```markdown
We want to migrate this existing repository incrementally and **non-destructively** to our **Garden Plot Blueprint** (`~/code/garden/soil/plot-blueprint.md`).
Important: **Do not change business logic and do not move product source directories without my explicit approval.** Focus on structure, documentation, agent readiness, DevEx, quality gates, README brand, and repo hygiene.

### Rules & Umbrella Defaults (replace `{{...}}` variables; swap for custom values if self-hosting)
- **Language:** Write all repository docs, templates, `AGENTS.md`, and code comments in **English**.
- Use the optional local Garden profile. Omit unset branding and never publish unresolved tokens.

### Phase 1: Audit & Gap Analysis (read-only!)
Inspect the current repo, estimate its appropriate scale (`Pot`, `Bed`, `Plot`, `Field`), and produce a compact current-vs-target table covering:
1. **Repo layout & hygiene:** Directory structure, stray scratch/plan files, `.gitignore`, `.editorconfig`, `.env.example`.
2. **README, brand & documentation:** Current `README.md` (badge spam, missing no-fluff hero, irrelevant or missing project links?), `docs/`, ADRs, stale/duplicated prose, missing 3-pillar split (`internals/`, `operations/`, optional `user/`).
3. **Agent readiness (Soil):** Existing `AGENTS.md` / `CLAUDE.md` / `.cursorrules` / skills — any duplicates, contradictions, or bloated context? Is `t3.json` present?
4. **DevEx & task interface:** How do you run locally, how do you test, are tool versions pinned, is there one unified command interface?
5. **Quality gates & CI (Mulch):** Is there a fast local `check-changed`, does local match CI, are there pre-commit hooks or dead-code/lint checks?
6. **Governance & config:** PR template, issue templates, `dependabot.yml`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `ACCESSIBILITY.md`, secret hygiene.

### Phase 2: Migration Plan for Approval (STOP & wait for my OK)
Propose a prioritized plan in **small, safe steps**:
- **Quick wins (immediate, zero risk):** e.g. consolidate `AGENTS.md` + `CLAUDE.md` (`@AGENTS.md`), unify `.agents/skills`, add `t3.json`, `.github/` (PR template, issue templates, `dependabot.yml`), `CODE_OF_CONDUCT.md`, `SECURITY.md` (`{{SECURITY_EMAIL}}`), `ACCESSIBILITY.md` (`{{INFO_EMAIL}}`), `.env.example` — **no** `.plot-template.json`.
- **Docs & README consolidation:** Update `README.md` to the no-fluff hero standard (centered icon, `<h1 align="center">`, one-liner, `·` link bar with Docs and relevant support links, optional `.github/readme/hero.webp`, direct human voice); move existing docs into `docs/internals/` (numbered starting at `00_glossary.md`, `01_architecture.md`) and `docs/operations/` (`00_development.md`); cut stale prose instead of copying it.
- **DevEx & gates:** Unified tasks (`setup`, `dev`, `check-changed`, `check-all`) with CI-local parity.
- **Optional / later:** Larger structural changes (e.g. monorepo split, custom linters, context-budget check).

Clearly mark which existing files would be deleted, moved, or merged. **Wait for my approval before modifying any files.**

### Phase 3: Execution & Verification (after my OK)
- Execute only the approved steps cleanly.
- Keep `AGENTS.md` concise (< 200 lines) with a routing table to `docs/` and the real project-specific footguns from this repo.
- Verify after changes:
  - Do all internal Markdown links in `README.md`, `AGENTS.md`, and `docs/` resolve?
  - Do the local check and test commands pass cleanly?
  - Is the diff strictly scoped to structure/docs/tooling with no unintended code changes?
- Finish with a concise summary of changes and any remaining follow-ups.
```
