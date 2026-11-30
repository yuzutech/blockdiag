import sys
from pathlib import Path

import blockdiag

sys.path.insert(0, str(Path(__file__).parent / '_ext'))

project = 'blockdiag'
author = 'Takeshi Komiya and the blockdiag contributors'
copyright = '2011, Takeshi Komiya'
release = blockdiag.__version__
version = release

extensions = ['diagram']
exclude_patterns = ['_build']

html_theme = 'furo'
html_title = f'blockdiag {release}'
html_static_path = ['_static']
html_css_files = ['diagram.css']
html_theme_options = {
    'source_repository': 'https://github.com/yuzutech/blockdiag/',
    'source_branch': 'master',
    'source_directory': 'docs/',
}
