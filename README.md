<p align="center"><img src=".github/readme/emblem.png" width="108" height="108" alt="A domed glasshouse with golden doors surrounded by palms" /></p>

<h1 align="center">Garden</h1>

<p align="center"><strong>You're the gardener.</strong> Give your AI agents a plot of their own and the tools to tend it.</p>

<p align="center">
  <a href="https://github.com/KyleDerZweite/garden/generate"><strong>Use this template</strong></a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="soil/README.md">Field guide</a> ·
  <a href="https://github.com/KyleDerZweite/plot">Plot template</a>
</p>

<p align="center"><img src=".github/readme/hero.webp" width="100%" alt="A gardener and three small robots tending separate beds around a glasshouse and lily pond" /></p>

## What grows here is up to you

You decide what to plant, how much room it gets and when it's ready to ship.
Your agents can work independently when each project has a clear goal, a way
to check the result and a boundary where they need your judgment.

Say you're growing a small command-line tool. Leave a note in
`plots/context/plot/releases.md` for whichever agent picks it up next.

> - **Goal** — Let a maintainer list unpublished releases as JSON.
> - **Check** — An empty repository prints `[]`. Run `just test` in the project.
> - **Boundary** — Read from GitHub only. Ask before changing the output format.

The agent can implement the command, test it and fix failures on its own.
If you have to explain the same edge case twice, turn it into a test in the
plot. The next agent inherits what you learned.

Garden gives those instructions and tools a home. Bring your own AI agent
or task runner. Creating a garden starts no jobs and grants no permissions.

## Quick start

Create a **private** repository from Garden and clone it before adding project notes.
Each project keeps its own history, instructions and CI.

Install Git, just and uv using the [host setup guide](soil/toolchain.md). Then run

```sh
just check-all
just status
```

An empty Garden is valid. For a new product, create a repository from the
[Plot template](https://github.com/KyleDerZweite/plot). For an existing product, keep its current repository. With
GitHub HTTPS access configured, clone it into your workspace using

```sh
uv run --no-project python shed/adopt.py OWNER/REPO --scale plot
just context plot/repo
```

Use the actual checkout name in place of `repo`. Choose a
[scale](GLOSSARY.md#choosing-a-scale) with `--scale pot|bed|plot|field`.
Repeating adoption returns the matching checkout without pulling or changing
branches. Follow [AGENTS.md](AGENTS.md) before editing a product.

## Project memory

A single project key connects a local directory with its optional Markdown
note. For example, `plot/demo` maps to the checkout `plots/plot/demo/` and
the private workspace file `plots/context/plot/demo.md`. A Field can group
independent products such as `field/tools/editor`.

- `just status` shows local directories and notes, including missing checkouts.
- `just context demo` prints the note. Use the full key for ambiguous names.
- On another machine, clone the private Garden to read notes immediately.
  Fetch product code separately when needed.

Start a note with what the project does, a decision and its reason, where
to verify it, and one open question. Link to product docs for details.
Keep private maintenance decisions in the ignored `.local/TRACKER.md`.
Project discovery and notes grant no automation permissions.

## Workspace guide

- [Soil](soil/README.md) holds the blueprint, review prompts and design notes.
- [Shed routines](shed/routines/README.md) describe how to run a read-only task.
- [Greenhouse](greenhouse/README.md) describes machine handoffs.
- [Glossary](GLOSSARY.md) defines project scales and maintenance terms.

For local stack and branding defaults, copy the [profile example](soil/profile.example.md)
to `.agents/skills/garden-profile/SKILL.md`. This file stays on your machine.

## Contribute a reusable change

Apply the change in a clean checkout of the public template. Copy individual
reviewed files and run `just check-all` there. Review `git diff --cached`
before committing. Keep private history, context notes, machine details,
owner defaults and credentials out of the public repository. Update a private
workspace by applying the relevant template changes selectively.
