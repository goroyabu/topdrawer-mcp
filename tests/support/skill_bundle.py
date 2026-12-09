"""Integrity checks for the maintained skill's metadata and local Markdown links."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

import yaml


def validate_skill_bundle(skill_dir: Path) -> list[str]:
    root = skill_dir.resolve()
    entry = root / 'SKILL.md'
    if not entry.is_file():
        return ['Missing SKILL.md']
    text = entry.read_text(encoding='utf-8')
    lines = text.splitlines()
    if not lines or lines[0] != '---' or '---' not in lines[1:]:
        return ['SKILL.md requires YAML frontmatter']
    end = lines.index('---', 1)
    try:
        metadata = yaml.safe_load('\n'.join(lines[1:end]))
    except yaml.YAMLError as exc:
        return [f'Invalid SKILL.md YAML: {exc}']
    if not isinstance(metadata, dict):
        return ['SKILL.md frontmatter must be a mapping']
    errors = []
    name = metadata.get('name')
    if (not isinstance(name, str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name)
            or len(name) > 64 or name != root.name):
        errors.append('SKILL.md name must match its directory and follow naming rules')
    description = metadata.get('description')
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        errors.append('SKILL.md description must contain 1-1024 characters')
    for document in root.rglob('*.md'):
        fenced = False
        for line in document.read_text(encoding='utf-8').splitlines():
            if line.lstrip().startswith(('```', '~~~')):
                fenced = not fenced
                continue
            if fenced:
                continue
            for target in re.findall(r'\[[^\]]*\]\(([^\s)]+)\)', line):
                url = urlsplit(target)
                if url.scheme or url.netloc or not url.path:
                    continue
                resolved = (document.parent / unquote(url.path)).resolve()
                if not resolved.is_relative_to(root) or not resolved.is_file():
                    errors.append(f'{document.relative_to(root)}: invalid bundled link {target}')
    return errors
