#!/usr/bin/env python3
"""Validate skill frontmatter and required contributor-facing sections."""
from pathlib import Path
import re
import sys

import yaml

ROOT = Path(__file__).resolve().parent.parent
NAME = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')


def headings(body: str) -> list[tuple[str, str]]:
    """Split a Markdown body into (heading, content) pairs, ignoring fenced code."""
    pairs = []
    title = None
    content = []
    in_fence = False
    for line in body.splitlines():
        if line.lstrip().startswith(('```', '~~~')):
            in_fence = not in_fence
        elif not in_fence and re.match(r'^ {0,3}##\s+', line):
            if title is not None:
                pairs.append((title, '\n'.join(content)))
            title = line.strip().lstrip('#').strip().rstrip('#').strip()
            content = []
            continue
        content.append(line)
    if title is not None:
        pairs.append((title, '\n'.join(content)))
    return pairs


def validate_skill(path: Path) -> list[str]:
    errors = []
    text = path.read_text(encoding='utf-8')
    match = re.match(r'\A---\s*\n(.*?)\n---\s*(?:\n|\Z)', text, re.DOTALL)
    if not match:
        return [f'{path}: missing YAML frontmatter']
    try:
        metadata = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        return [f'{path}: invalid YAML frontmatter: {exc}']
    if not isinstance(metadata, dict):
        return [f'{path}: frontmatter must be a mapping']
    name = metadata.get('name')
    description = metadata.get('description')
    if not isinstance(name, str) or name != path.parent.name or len(name) > 64 or not NAME.fullmatch(name):
        errors.append(f'{path}: invalid name or name does not match directory')
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        errors.append(f'{path}: description must be a non-empty string of at most 1024 characters')
    body = text[match.end():]
    pairs = headings(body)
    for label, titles in [('Example request', {'example request'}), ('Output', {'output', 'expected output'})]:
        if not any(title.strip().lower() in titles and content.strip() for title, content in pairs):
            errors.append(f'{path}: missing or empty {label} section')
    return errors


def main() -> int:
    directory = ROOT / 'skills'
    if not directory.is_dir():
        print(f'{directory}: missing skills directory', file=sys.stderr)
        return 1
    skills = sorted(directory.iterdir())
    errors = [] if skills else ['No skills found']
    for skill in skills:
        if not skill.is_dir():
            errors.append(f'{skill}: expected a skill directory')
        elif not (skill / 'SKILL.md').is_file():
            errors.append(f'{skill}: missing SKILL.md')
        else:
            errors.extend(validate_skill(skill / 'SKILL.md'))
    for error in errors:
        print(error, file=sys.stderr)
    print(f'Checked {len(skills)} skills; {len(errors)} errors')
    return int(bool(errors))


if __name__ == '__main__':
    sys.exit(main())
