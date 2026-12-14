# Gardener architecture

Status — proposed. Start with one private pilot repository.

Garden owns reusable conventions. Plot supplies initial files once. Each
project owns its commands and CI. Gardener runs independently of a developer
checkout. Never mount the Garden workspace into a worker.

## One service, one disposable runner per attempt

Run a TypeScript service under rootless Podman with a persistent SQLite volume.
Start with one worker. Keep the GitHub App key and Discord credentials in the
service. Give the runner a checkout at a specific commit and a bounded task.
The runner returns a patch and check results. Only the service can publish.
Use an operator-managed project record keyed by GitHub repository ID for
installation, allowed branches, trusted checks, budget and Discord channel.
Changes in a PR cannot expand those permissions.

## Reconcile a pull request

1. Verify GitHub deliveries, persist their IDs and enqueue the PR atomically.
   Reconcile open enrolled PRs periodically to recover missed events.
2. Lease one PR at a time. Fetch current head, checks and unresolved reviews.
   Ignore closed PRs, forks, bot echoes and superseded results. Deduplicate
   work by repository, PR, head and actionable feedback IDs.
3. In observe mode, record a proposed action and its evidence. In repair mode,
   require explicit enrollment by a maintainer. Only repair designated branches.
   Feed bounded, redacted failure excerpts and prior attempts to the agent.
4. Run trusted checks and an independent review on the candidate. Block changes
   to workflows, permissions and deployment configuration. Recheck the head
   before publishing a fast-forward commit. Discard stale work.
5. Persist publication intent before writing. After a timeout, look for the
   candidate on GitHub before retrying. Wait for remote CI. Cap repairs at
   two per incident across bot commits, then request a decision.
6. Leave merge and production release to maintainers initially. Deploy staging
   through project CI and verify the running revision before claiming success.

## Operator experience

GitHub owns code, reviews and checks. Discord gets one thread per PR with
a link, current state, blocking question and final outcome. Start read-only.
Later, map authenticated Discord commands to explicit project permissions.
Public feedback can become a proposed issue. It cannot authorize execution.

Before enabling writes, replay duplicate deliveries, a new head during a run,
a restart after a successful push and persistent failing CI against a local
bare remote. Expect one effective fix, no stale writes and bounded retries.
