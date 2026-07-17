# Dynamo - log-report (fixed Terminal-Bench 2 / Harbor task)

The complete, repaired Harbor task lives under `task/`.

Original problem: a broken authoring of a simple access-log parsing task. The fixes
cover four axes - task.toml format, the Dockerfile/environment, the verifier, and
instruction.md. See `task/README.md` for the task itself.

Local verification (podman/docker):
- oracle  -> reward 1 (4/4 tests pass)
- nop     -> reward 0 (4/4 tests fail)
- a bugged oracle that miscounts -> reward 0 (verifier catches it)
