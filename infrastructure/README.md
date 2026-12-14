# Infrastructure

In a private workspace, add a short note per machine only when needed.
Record its role, checkout location, prerequisites, verification command
and recovery procedure. Reference the service's own runbook for details.
Keep secrets in a credential manager and runtime data outside Git.

On a new machine, run `just check-all` and `just status` before assigning
work. A project with context alone can be reviewed for planning. Fetch
its checkout before running project tasks.
