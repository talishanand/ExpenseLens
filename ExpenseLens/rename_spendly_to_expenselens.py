from pathlib import Path

root = Path(__file__).resolve().parent

replacements = [
    ('EXPENSELENS', 'EXPENSELENS'),
    ('ExpenseLens', 'ExpenseLens'),
    ('expenselens', 'expenselens'),
    ('@expenselens.com', '@expenselens.com'),
    ('@expenselens.app', '@expenselens.app'),
    ('test_expenselens.db', 'test_expenselens.db'),
    ('expenselens.db', 'expenselens.db'),
    ('EXPENSELENS_TEST_DB', 'EXPENSELENS_TEST_DB'),
    ('expenselens-', 'expenselens-'),
]

changed_files = []
for path in root.rglob('*'):
    if path.is_dir():
        continue
    if '.venv' in path.parts:
        continue
    if path.suffix.lower() in {'.pyc', '.db', '.exe', '.dll', '.pyd', '.so'}:
        continue
    try:
        text = path.read_text(encoding='utf8')
    except Exception:
        continue
    original = text
    for old, new in replacements:
        text = text.replace(old, new)
    if path.name == 'package.json':
        text = text.replace('"name": "expenselens-main"', '"name": "expenselens-main"')
    if text != original:
        path.write_text(text, encoding='utf8')
        changed_files.append(str(path.relative_to(root)))

rename_map = {
    root / 'expenselens-main': root / 'expenselens-main',
    root / 'expenselens-main' / 'expenselens.db': root / 'expenselens-main' / 'expenselens.db',
    root / 'expenselens-main' / 'expenselens-backup.db': root / 'expenselens-main' / 'expenselens-backup.db',
    root / 'expenselens-main' / '.claude' / 'agents' / 'expenselens-quality-reviewer.md': root / 'expenselens-main' / '.claude' / 'agents' / 'expenselens-quality-reviewer.md',
    root / 'expenselens-main' / '.claude' / 'agents' / 'expenselens-security-reviewer.md': root / 'expenselens-main' / '.claude' / 'agents' / 'expenselens-security-reviewer.md',
    root / 'expenselens-main' / '.claude' / 'agents' / 'expenselens-test-runner.md': root / 'expenselens-main' / '.claude' / 'agents' / 'expenselens-test-runner.md',
    root / 'expenselens-main' / '.claude' / 'agents' / 'expenselens-test-writer.md': root / 'expenselens-main' / '.claude' / 'agents' / 'expenselens-test-writer.md',
}

renamed = []
for old_path, new_path in rename_map.items():
    if old_path.exists():
        if new_path.exists():
            raise FileExistsError(f'{new_path} already exists')
        old_path.rename(new_path)
        renamed.append(f'{old_path.relative_to(root)} -> {new_path.relative_to(root)}')

print('changed_files:')
for f in changed_files:
    print(f)
print('renamed:')
for f in renamed:
    print(f)
