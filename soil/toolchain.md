# Host tools

Garden uses Git, [just](https://just.systems/) and [uv](https://docs.astral.sh/uv/).
Run these from the workspace root. The checked-in `.python-version` selects
Python 3.14. Garden uses only the standard library.

```sh
uv python install 3.14
uv run --no-project python --version
just check-all
just status
```

A product can pin a different Python version. In a uv project with a lockfile,
run `uv sync --locked` from its root and use its own just recipes or
`uv run --locked`. Keep project dependencies in the product.

## Node projects

Install [fnm](https://github.com/Schniz/fnm) on the host. For zsh, add
`eval "$(fnm env --use-on-cd --shell zsh)"` to `~/.zshrc` once. Open a new
shell and enter the product directory. With a committed `.node-version` or
`.nvmrc`, run

```sh
fnm install
fnm use
node --version
```

For a new project, choose a supported Node LTS release and record the selected
version in `.node-version`. Respect the package manager and version specified
by the project's `packageManager` field. For pnpm with a lockfile use
`pnpm install --frozen-lockfile`. Garden itself needs no Node installation.
