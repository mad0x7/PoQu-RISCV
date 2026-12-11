"""Check repository-local Markdown links and images against publishable files."""
from functools import cache
from pathlib import Path
from urllib.parse import unquote, urlsplit
import os
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
INLINE = re.compile(r'\]\((<[^>]+>|(?:[^()\n]|\([^()\n]*\))+)\)')
REFERENCE = re.compile(r'^\s{0,3}\[[^\]]+\]:\s*(<[^>]+>|\S+)')


@cache
def content(path):
    markdown = (ROOT / path).read_text(encoding='utf-8')
    return re.sub(r'^\s*(`{3,}|~{3,})[^\n]*\n.*?^\s*\1\s*$', '', markdown, flags=re.M | re.S)


@cache
def anchors(path):
    found = set()
    for heading in re.findall(r'^#{1,6}\s+(.+)$', content(path), re.M):
        base = re.sub(r'[^\w\- ]', '', heading.lower()).strip().replace(' ', '-')
        slug = base
        index = 0
        while slug in found:
            index += 1
            slug = f'{base}-{index}'
        found.add(slug)
    return found


def main():
    raw = subprocess.check_output(['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'], cwd=ROOT)
    files = {Path(os.fsdecode(name)) for name in raw.split(b'\0') if name and (ROOT / os.fsdecode(name)).is_file()}
    allowed = files | {parent for item in files for parent in item.parents}
    documents = sorted(path for path in files if path.suffix.lower() == '.md')
    total = 0
    errors = []
    for doc in documents:
        for line in content(doc).splitlines():
            for raw_link in [*INLINE.findall(line), *REFERENCE.findall(line)]:
                link = raw_link.strip('<>')
                parts = urlsplit(link)
                if parts.scheme in ('https', 'http', 'mailto'):
                    continue
                total += 1
                target = Path(os.path.normpath(doc.parent / unquote(parts.path))) if parts.path else doc
                anchor = unquote(parts.fragment)
                if parts.scheme or parts.netloc or target not in allowed:
                    errors.append(f'{doc}: missing or nonportable target {link}')
                elif anchor and target.suffix.lower() == '.md' and anchor not in anchors(target):
                    errors.append(f'{doc}: missing heading {link}')
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'PASS: {total} local links and images across {len(documents)} Markdown documents')
    return 0


if __name__ == '__main__':
    sys.exit(main())
