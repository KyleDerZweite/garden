# Garden Glossary

Garden uses gardening terms for project boundaries and recurring practices.
Use standard engineering terms for GitHub events, permissions, run states and
incident reports. A maintainer should understand a failure from the log alone.

## People and automation

* **Maintainer:** The person who sets product direction, grants permissions and owns release decisions.
* **Gardener:** The service under development that monitors enrolled projects and coordinates work within maintainer-defined limits.
* **Worker:** An isolated process that attempts one task. A worker can propose a patch. Gardener decides whether policy permits publication.
* **Software factory:** The whole workflow from a brief through implementation, verification, release and feedback. Garden supplies the conventions. Gardener operates the automated parts.

## Factory operations

* **GitHub App:** Gardener’s identity on GitHub. Its installation determines which repositories and permissions are available.
* **Webhook:** A notification that something changed. Gardener reads the current PR state before deciding what to do.
* **Job queue:** A durable list of pending work. A worker claims a job for a limited time so another worker can recover it after a crash.
* **PR reconciliation:** Comparing the latest commit, checks and review threads with recorded work to decide whether to act, wait or stop.
* **Observe mode:** Report findings without changing the project.
* **Repair mode:** Allow a bounded fix on an authorized branch. Merge and deployment require separate permissions.
* **Discord integration:** A way to share progress and ask for decisions. A message alone cannot grant repository access.
* **Deployment:** Installing a specific build in a target environment. Harvest follows when verification succeeds.

## Project Scale and Tooling

* **Garden:** The root workspace and methodology repo. Holds global rules, agent skills, helper scripts, and the directory where all projects live.
* **Pot:** An experiment or scratch workspace without a maintenance commitment.
* **Bed:** A small, focused utility, library, CLI tool, or single-purpose service.
* **Plot:** One product with several capabilities that ship together. Existing products can qualify regardless of origin.
* **Field:** A group of independently released products or services that need coordination.
* **Plot template** (`plot` on GitHub): The shared starting point for any scale. Using the template does not determine the scale.
* **Shed:** The workspace toolbox (`shed/`) for onboarding, context lookup and checks.
* **Routines:** Repeatable tasks in `shed/routines/`. Each describes its inputs, permissions and stop condition. Scheduling is separate.
* **Greenhouse:** Host and environment runbooks in `greenhouse/`. Private copies record deployment targets and recovery procedures.

## Infrastructure & Environment

* **Soil:** Context, architecture, and documentation (`AGENTS.md`, specs, types, schemas). Healthy soil lets agents produce reliable code; poor soil causes hallucinations.
* **Compost:** Recycled lessons learned—post-mortems, deleted legacy code, and failed experiments turned into sharper prompts, rules, and constraints.
* **Mulch:** Preventive quality checks (linters, tests, pre-commit hooks, CI). Protects the codebase from regression and tech debt.
* **Trellis:** Frameworks, strict interfaces, and boilerplate schemas that give AI-generated code a rigid structure to grow along instead of sprawling wildly.
* **Drainage:** Error handling, logging, rate-limiting, and cleanup routines that prevent failures from flooding or stalling the core system.

## From idea to production

* **Seed:** A brief with a user, an observable outcome and constraints. A GitHub issue can hold a seed.
* **Germination:** The first working slice passes its acceptance example in a clean checkout. Creating a repository alone does not count.
* **Harvest:** A release verified at its destination. For a service, check the deployed revision. For a library, install the published version and run a smoke test.

Keep **scale**, **maturity** and **automation permissions** independent.
For example, a proposed image editor is a Plot at concept stage with no automation
enabled. A draft PR is a GitHub state. It says nothing about project scale.
A green CI run, a merged PR and a verified release are separate events.

## Lifecycle & Growth

* **Direct Sow:** Zero-shot generation directly into a repo for small, low-risk scripts or features.
* **Transplant (Seedling):** Adopting an existing project or moving a proven prototype into a maintained product.
* **Hardening Off:** Staging, canary releases, and stress-testing. Gradually exposing new agent-built code to real traffic, edge cases, and hardware limits.
* **Annuals:** Disposable software—one-off scrapers, temporary tools, or short-lived experiments built to be discarded.
* **Perennials:** Core long-term systems and platforms designed to run for years with minimal ongoing maintenance.
* **Bolting:** Over-engineering and scope creep. When an agent prematurely generates excessive abstractions for a simple problem, making the output unmaintainable.

## Maintenance Practices

* **Pruning:** Deliberate refactoring and code deletion. Cutting unused features and bloat to keep context windows lean and fast.
* **Deadheading:** Routine housekeeping—removing stale feature flags, merged branches, dead endpoints, and obsolete docs.
* **Thinning:** Consolidation. When multiple scripts, services, or agent prompts solve the same problem, keep only the strongest one.
* **Weeding:** Early tech-debt removal—pulling unnecessary dependencies, duplicated logic, and quick hacks before their roots spread.
* **Pest Control:** Security, monitoring, and runtime protection against prompt injections, broken upstream APIs, and silent failures.
* **Irrigation:** Steady resource flow—API credits, compute, fresh data pipelines, and real user feedback.

## Scaling & Operations

* **Companion Planting:** Multi-agent orchestration where specialized agents (e.g., coder, tester, reviewer) operate side-by-side in the same plot.
* **Succession Planting:** Continuous delivery—shipping vertical slices so that while Feature A is deployed, Feature B is in staging and Feature C is being specified.
* **Crop Rotation:** Alternating focus cycles (Feature growth -> Stabilization/Refactoring -> Infrastructure upgrades) to prevent system exhaustion.
* **Hardiness Zone:** Environmental and operational constraints (cloud vs. local-first, latency, privacy, power draw, hardware tolerances) that dictate what can survive in production.

## Choosing a scale

Classify the unit you intend to maintain. Apply the first matching rule.

1. **Field** coordinates independently released products or services with shared
   contracts. They may share one monorepo. Classify each child separately.
2. **Pot** explores a question without a maintenance promise. A local scratch
   workspace can stay here until there is an owned deliverable.
3. **Bed** has one narrow operational or API contract, such as a file conversion
   library or a single deployment definition. It can be production-grade.
4. **Plot** owns a product outcome across several capabilities that ship
   together. A CLI with a protocol and user experience can be a Plot.

A second package, more lines of code or a new language alone never changes
scale. Promote a Bed when it acquires a product workflow. Promote a Plot
when independent releases require coordination. Record maturity separately.
A concept can target a Plot and a mature library can remain a Bed.

## Maintenance

Choose maintenance independently from scale and maturity. Each Field member
has its own state. State changes never grant automation permissions.

* **Growing** — actively developing features and fixing defects.
* **Established** — maintaining a stable interface and reviewing dependencies.
* **Dormant** — paused intentionally. Reassess before scheduling routine work.
* **Wild** — exploratory work without a support commitment.
* **Compost** — retired. Preserve useful lessons and provenance. This label
  never authorizes deletion, archival or removal of access.
