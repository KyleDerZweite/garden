# Read-only project audit

Use this prompt when a maintainer wants an assessment before migration.
Supply the project, areas of interest and a report destination outside the
checkout. Leave source files, Git state, issues and pull requests untouched.

1. Read the local instructions, relevant docs, architecture, configurations
   and recent commits. If available, inspect current and recently merged PRs.
   Record the revision reviewed and any evidence you could not access.
2. Identify what works well and should stay. Check actual user flows, visual
   states and design tokens where relevant. Describe each gap with a specific
   example, the affected files and its impact.
3. Prioritize a small set of changes. For each, explain the current behavior,
   intended outcome, implementation steps, effort, risk and acceptance check.
   Flag moves, removals and changes in ownership for explicit approval.
4. Deliver one accessible, offline HTML report. Lead with the decisions the
   maintainer needs to make. Use inline CSS, scripts and SVG only. Show UI
   changes using realistic before-and-after mockups in the product's style.
   Illustrate proposed data flows with labeled diagrams. Use clear navigation
   and a high-contrast dark theme. Escape repository and PR content as text.

Stop after the report. Wait for approval before implementing any proposal.
