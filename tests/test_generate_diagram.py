# -*- coding: utf-8 -*-
#  Copyright 2011 Takeshi KOMIYA
#
#  Licensed under the Apache License, Version 2.0 (the "License");
#  you may not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License.

import io
import os
import re
import sys
from xml.etree import ElementTree

import pytest

import blockdiag
import blockdiag.command
from tests.utils import capture_stderr, supported_pdf, supported_pil

TESTDIR = os.path.dirname(__file__)
FONTPATH = os.path.join(TESTDIR, 'VLGothic', 'VL-Gothic-Regular.ttf')


def get_fontpath(testdir):
    return os.path.join(testdir, 'VLGothic', 'VL-Gothic-Regular.ttf')


def get_diagram_files(testdir):
    diagramsdir = os.path.join(testdir, 'diagrams')

    skipped = ['README', 'debian-logo-256color-palettealpha.png',
               'errors', 'invalid.txt', 'white.gif']
    for file in os.listdir(diagramsdir):
        if file in skipped:
            pass
        else:
            yield os.path.join(diagramsdir, file)


base_path = os.path.dirname(__file__)
files = get_diagram_files(base_path)
generate_testdata = []
generate_with_separate_testdata = []
for file_source in files:
    generate_testdata.append((file_source, 'svg', []))
    generate_testdata.append((file_source, 'png', []))
    generate_testdata.append((file_source, 'png', ['--antialias']))
    generate_testdata.append((file_source, 'pdf', []))
    if re.search('separate', file_source):
        generate_with_separate_testdata.append((file_source, 'svg', ['--separate']))
        generate_with_separate_testdata.append((file_source, 'png', ['--separate']))
        generate_with_separate_testdata.append((file_source, 'png', ['--separate', '--antialias']))
        generate_with_separate_testdata.append((file_source, 'pdf', ['--separate']))


@pytest.mark.parametrize("source,file_type,options", generate_with_separate_testdata)
def test_generate_with_separate_option(source, file_type, options, tmp_path):
    generate(source, file_type, options, tmp_path)


@pytest.mark.parametrize("source,file_type,options", generate_testdata)
def test_generate(source, file_type, options, tmp_path):
    generate(source, file_type, options, tmp_path)


def skip_unless_supported(file_type):
    if file_type == 'png':
        if not supported_pil():
            pytest.skip('Pillow is not available')
    elif file_type == 'pdf':
        if not supported_pdf():
            pytest.skip('reportlab is not available')
    else:
        return

    if os.environ.get('ALL_TESTS') is None:
        pytest.skip('Skipped by default. To enable it, specify $ALL_TESTS=1')


@capture_stderr
def generate(source, file_type, options, tmp_path):
    skip_unless_supported(file_type)

    outfile = str(tmp_path / 'diagram')
    blockdiag.command.main(['--debug', '-T', file_type, '-o', outfile, source] + list(options))


def test_not_exist_font_config_option():
    args = ['-f', '/font_is_not_exist', '-f', FONTPATH, 'input.diag']
    options = blockdiag.command.BlockdiagOptions(blockdiag).parse(args)

    from blockdiag.utils.bootstrap import detectfont
    assert detectfont(options) == FONTPATH


def test_stdin(tmp_path, monkeypatch):
    diagpath = os.path.join(TESTDIR, 'diagrams', 'single_edge.diag')
    with open(diagpath) as fd:
        monkeypatch.setattr(sys, 'stdin', io.StringIO(fd.read()))

    outfile = tmp_path / 'diagram.svg'
    ret = blockdiag.command.main(['-T', 'SVG', '-o', str(outfile), '-'])

    assert ret == 0
    assert outfile.stat().st_size > 0


@capture_stderr
def test_ghostscript_not_found(tmp_path, monkeypatch):
    diagpath = os.path.join(TESTDIR, 'diagrams', 'background_url_image.diag')
    monkeypatch.setenv('PATH', '')

    outfile = tmp_path / 'diagram.svg'
    ret = blockdiag.command.main(['-T', 'SVG', '-o', str(outfile), diagpath])

    assert 'Could not convert image:' in sys.stderr.getvalue()
    assert ret == 0


@capture_stderr
def test_svg_includes_source_code_tag(tmp_path):
    diagpath = os.path.join(TESTDIR, 'diagrams', 'single_edge.diag')

    outfile = tmp_path / 'diagram.svg'
    blockdiag.command.main(['-T', 'SVG', '-o', str(outfile), diagpath])

    # compare embeded source code
    with open(diagpath) as fd:
        source_code = fd.read()
    tree = ElementTree.parse(outfile)
    desc = tree.find('{http://www.w3.org/2000/svg}desc')

    # strip spaces
    source_code = re.sub(r'\s+', ' ', source_code)
    embeded = re.sub(r'\s+', ' ', desc.text)
    assert source_code == embeded


@capture_stderr
def test_svg_sanitizes_url_on_error(tmp_path):
    diagpath = os.path.join(TESTDIR, 'diagrams', 'background_url_local.diag')

    outfile = tmp_path / 'diagram.svg'
    ret = blockdiag.command.main(['-T', 'SVG', '-o', str(outfile), diagpath])
    tree = ElementTree.parse(outfile)
    images = tree.findall('{http://www.w3.org/2000/svg}image')
    valid_url, invalid_url = [image.attrib.get('{http://www.w3.org/1999/xlink}href') for image in images]

    assert valid_url
    assert not invalid_url
    assert 'unknown image type:' in sys.stderr.getvalue()
    assert ret == 0
