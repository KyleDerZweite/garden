# Shed routines

Start with a manual `just status` from the Garden root. An existing task
runner can invoke the same command in a private checkout. Send results only
to the workspace owner. The report can contain private project names.

For each recurring task, record the target machine, command, scope, trigger,
output destination and stop condition. Enable schedules separately on one
machine at a time. This template installs no scheduler and grants no write
permissions. See [Gardener](../soil/gardener.md) for future PR handling.
