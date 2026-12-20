"""Check the local, publishable kit without fetching external content."""
from pathlib import Path
import re

root = Path(__file__).resolve().parent
skills = list(root.glob('skills/*/SKILL.md'))
assert len(skills) == 3
for skill in skills:
    head = skill.read_text().split('---', 2)[1]
    assert 'name: ' + skill.parent.name in head and 'description:' in head
for doc in root.rglob('*.md'):
    if doc.name.startswith('x-') or doc.is_symlink():
        continue
    for link in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
        if link.startswith('https://'):
            continue
        target = (doc.parent / link).resolve()
        assert root in target.parents and target.is_file(), (doc, link)
print('Local links and skill headers passed')
