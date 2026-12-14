"""Read workspace context without running code from individual projects."""

import argparse
from pathlib import Path

from adopt import PLOTS, SCALES


def children(directory):
    if directory.is_symlink() or not directory.is_dir():
        return []
    return [p for p in directory.iterdir() if not p.is_symlink() and not p.name.startswith(".")]


def entries(base, notes=False):
    """Match the same project keys on machines with different checkouts."""
    for scale in SCALES:
        for path in children(base / scale):
            if notes:
                if path.is_file() and path.suffix == ".md":
                    yield path
            elif path.is_dir():
                yield path
            if scale == "field" and path.is_dir() and (notes or not (path / ".git").exists()):
                for member in children(path):
                    if notes:
                        if member.is_file() and member.suffix == ".md":
                            yield member
                    elif member.is_dir():
                        yield member


def inventory(root=PLOTS):
    if root.is_symlink() or (root / "context").is_symlink():
        raise ValueError("Refusing a symlink at the workspace or context root")
    notes = root / "context"
    local = {p.relative_to(root).as_posix() for p in entries(root)}
    docs = {p.relative_to(notes).with_suffix("").as_posix(): p for p in entries(notes, True)}
    return {key: (key in local, docs.get(key)) for key in sorted(local | docs.keys())}


def report(projects, name=None):
    if name is None:
        if not projects:
            return "No plots or context notes yet."
        return "\n".join(
            f"{key}\t{'present' if present else 'absent'}\t{'context' if doc else 'no context'}"
            for key, (present, doc) in projects.items()
        )
    matches = [key for key in projects if name in (key, key.split("/")[-1])]
    if not matches:
        raise ValueError("Unknown project. Run just status to see project keys.")
    if len(matches) > 1:
        raise ValueError("Choose a full project key from " + ", ".join(matches))
    key = matches[0]
    present, doc = projects[key]
    location = f"plots/{key}" if present else "absent on this machine"
    text = doc.read_text(encoding="utf-8").strip() if doc else f"Add context in plots/context/{key}.md"
    return f"{key} · {location}\n\n{text}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?")
    args = parser.parse_args()
    try:
        print(report(inventory(), args.project))
    except (ValueError, OSError) as exc:
        parser.exit(1, f"{exc}\n")
