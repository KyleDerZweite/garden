default:
    @just --list

test:
    uv run --no-project python -m unittest discover -s shed

check-all: test

# List projects and context availability on this machine.
status:
    @uv run --no-project python shed/context.py

# Read a project by name or by its full key, such as field/group/member.
context project:
    @uv run --no-project python shed/context.py -- {{quote(project)}}
