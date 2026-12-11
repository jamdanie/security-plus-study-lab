"""Validate public Anki imports without importing them into Anki."""
from pathlib import Path
import re
import sys


def check_deck(path):
    errors, fronts, count = [], set(), 0
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        count += 1
        fields = line.split("\t")
        if len(fields) != 3 or any(not field.strip() for field in fields):
            errors.append(f"{path.name}:{number}: expected three nonempty tab-separated fields")
            continue
        front, back, tags = fields
        if front in fronts:
            errors.append(f"{path.name}:{number}: duplicate front")
        fronts.add(front)
    if count != 3:
        errors.append(f"{path.name}: expected three notes; found {count}")
    return errors, count


def check_repository(root):
    folder = root / "anki"
    files = sorted(folder.glob("*.txt"))
    errors, notes = [], 0
    if not files:
        errors.append("No public Anki text files found")
    index = folder / "README.md"
    if not index.is_file():
        return errors + ["Missing anki/README.md"], len(files), notes
    links = re.findall(r"\]\(([^)#]+\.txt)\)", index.read_text(encoding="utf-8"))
    names = {file.name for file in files}
    if len(links) != len(set(links)):
        errors.append("Duplicate card-file links in anki/README.md")
    for name in sorted(names - set(links)):
        errors.append(f"Card file missing from index: {name}")
    for name in sorted(set(links) - names):
        errors.append(f"Indexed card file missing: {name}")
    for file in files:
        found, count = check_deck(file)
        errors.extend(found)
        notes += count
    return errors, len(files), notes


if __name__ == "__main__":
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    errors, decks, notes = check_repository(root)
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print(f"Public Anki structure passed: {decks} files, {notes} notes, complete index.")
