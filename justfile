default:
    @just --list

test:
    python3 -m unittest discover -s shed

check-all: test

# List projects and context availability on this machine.
status:
    @python3 shed/context.py

# Read a project by name or by its full key, such as field/group/member.
context project:
    @python3 shed/context.py -- {{quote(project)}}
