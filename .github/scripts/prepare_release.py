#!/usr/bin/env python3
"""Prepare a release: set the version and extract the release notes.

Usage: prepare_release.py VERSION NOTES_FILE

- set ``__version__`` in src/blockdiag/__init__.py
- find the section of the version in CHANGES.rst; an "Unreleased" or
  "X.Y.Z (unreleased)" section is renamed to "VERSION (YYYY-MM-DD)"
- write the content of this section to NOTES_FILE
"""

import datetime
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INIT = ROOT / 'src' / 'blockdiag' / '__init__.py'
CHANGES = ROOT / 'CHANGES.rst'


def set_version(version):
    source = INIT.read_text(encoding='utf-8')
    source, count = re.subn(r"^__version__ = '[^']*'$",
                            "__version__ = '%s'" % version,
                            source, flags=re.MULTILINE)
    if count != 1:
        sys.exit('Unable to find __version__ in %s' % INIT)
    INIT.write_text(source, encoding='utf-8')


def sections(lines):
    """Return the index of the title of each section (underlined with -)."""
    return [i for i in range(len(lines) - 1)
            if lines[i].strip() and re.fullmatch(r'-{3,}', lines[i + 1])]


def release_notes(version):
    lines = CHANGES.read_text(encoding='utf-8').splitlines()
    titles = sections(lines)

    def find(predicate):
        return next((i for i in titles if predicate(lines[i].strip())), None)

    # "Unreleased" or "X.Y.Z (unreleased)", whatever the version
    start = find(lambda title: 'unreleased' in title.lower())
    if start is None:
        start = find(lambda title: title.split(' ')[0] == version)
        if start is None:
            sys.exit('Unable to find a section "%s (...)" or "Unreleased" '
                     'in %s' % (version, CHANGES.name))
    else:
        title = '%s (%s)' % (version, datetime.date.today().isoformat())
        lines[start:start + 2] = [title, '-' * len(title)]
        CHANGES.write_text('\n'.join(lines) + '\n', encoding='utf-8')

    end = next((i for i in titles if i > start), len(lines))
    notes = '\n'.join(lines[start + 2:end]).strip()
    if not notes:
        sys.exit('The section of the version %s is empty in %s' %
                 (version, CHANGES.name))
    return notes


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    version, notes_file = sys.argv[1:]
    if not re.fullmatch(r'\d+\.\d+\.\d+', version):
        sys.exit('Invalid version: %s (expected X.Y.Z)' % version)

    notes = release_notes(version)
    set_version(version)
    Path(notes_file).write_text(notes + '\n', encoding='utf-8')
    print(notes)


if __name__ == '__main__':
    main()
