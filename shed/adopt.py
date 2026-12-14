"""Clone one GitHub project into the local Garden without changing its files."""

import argparse
import re
import subprocess
from pathlib import Path

PLOTS = Path(__file__).resolve().parents[1] / "plots"


SCALES = ("pot", "bed", "plot", "field")


def adopt(source, root=PLOTS, scale="plot"):
    match = re.fullmatch(
        r"(?:https://github\.com/)?([A-Za-z0-9][A-Za-z0-9-]*)/([\w.-]+)/?",
        source, re.ASCII,
    )
    if not match:
        raise ValueError("Expected OWNER/REPO or a GitHub HTTPS URL")
    owner, name = (part.lower() for part in match.groups())
    name = name.removesuffix(".git")
    if name in {"", ".", ".."}:
        raise ValueError("Invalid repository name")
    if scale not in SCALES:
        raise ValueError("Invalid scale")
    directory = root / scale
    matches = [p for p in directory.iterdir() if p.name.lower() == name] if directory.is_dir() else []
    if len(matches) > 1:
        raise ValueError("Ambiguous checkout name")
    destination = matches[0] if matches else directory / name
    if root.is_symlink() or directory.is_symlink() or destination.is_symlink():
        raise ValueError("Refusing a symlink in the checkout path")
    directory.mkdir(parents=True, exist_ok=True)
    url = f"https://github.com/{owner}/{name}.git"
    if destination.exists():
        if not (destination / ".git").is_dir():
            raise ValueError("Destination is not a standalone Git checkout")
        origin = subprocess.check_output(
            ["git", "-C", destination, "config", "--get", "remote.origin.url"], text=True
        ).strip()
        normalized = origin.lower().replace("git@github.com:", "https://github.com/")
        if normalized.removesuffix(".git") != url.removesuffix(".git"):
            raise ValueError("Existing checkout has a different origin")
    else:
        subprocess.run(["git", "clone", "--", url, destination], check=True)
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository")
    parser.add_argument("--scale", choices=SCALES, default="plot")
    args = parser.parse_args()
    try:
        print(adopt(args.repository, scale=args.scale))
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")
