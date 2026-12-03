"""Windows-only batch rename demo. Preview by default."""
import argparse
import os
from pathlib import Path


def make_plan(folder):
    files = sorted(
        (p for p in folder.iterdir()
         if not p.is_symlink() and p.is_file()
         and p.suffix.lower() == ".txt"),
        key=lambda p: p.name.casefold(),
    )
    plan = [(src, folder / f"note_{i:03d}.txt")
            for i, src in enumerate(files, 1)]
    for src, dst in plan:
        # Conservative: reject occupied targets, even another source file.
        if src.name != dst.name and os.path.lexists(dst):
            raise ValueError(f"Target already exists: {dst.name}")
    return [(src, dst) for src, dst in plan if src.name != dst.name]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if os.name != "nt":
        parser.error("This example supports Windows only.")
    folder = args.folder.resolve()
    if not folder.is_dir():
        parser.error("Folder does not exist or is not a directory.")
    try:
        plan = make_plan(folder)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Cannot build plan: {exc}\n")
    if not plan:
        print("No changes needed.")
        return
    for src, dst in plan:
        print(f"{src.name} -> {dst.name}")
    if not args.apply:
        print("Preview only. Add --apply to enable confirmation.")
        return
    if input("Type YES to execute this plan: ") != "YES":
        print("Cancelled.")
        return
    completed = 0
    try:
        for src, dst in plan:
            if src.is_symlink() or not src.is_file():
                raise ValueError(f"Source changed: {src.name}")
            # On Windows rename refuses an existing target.
            src.rename(dst)
            completed += 1
            print(f"OK: {src.name} -> {dst.name}")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Stopped after {completed} changes: {exc}\n"
                    "Completed changes were not rolled back.\n")
    print(f"Done: {completed} file(s).")


if __name__ == "__main__":
    main()
