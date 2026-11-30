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

import os

import pytest
from PIL import Image, ImageDraw, ImageFont

from blockdiag.imagedraw.png import ImageDrawEx
from blockdiag.utils import Size
from blockdiag.utils.fontmap import FontInfo

FONT_PATH = os.path.join(os.path.dirname(__file__),
                         'VLGothic', 'VL-Gothic-Regular.ttf')
MARGIN = 20


def count_ink(image):
    """Count the pixels that are not white"""
    return sum(1 for value in image.convert('L').tobytes() if value != 255)


def expected_ink(string, size):
    """Count the pixels of a text drawn on a canvas large enough to hold it"""
    ttfont = ImageFont.truetype(FONT_PATH, size)
    left, top, right, bottom = ttfont.getbbox(string)
    mask = Image.new('1', (right + MARGIN * 2, bottom + MARGIN * 2))
    ImageDraw.Draw(mask).text((MARGIN, MARGIN), string,
                              fill='white', font=ttfont)
    return sum(1 for value in mask.convert('L').tobytes() if value)


@pytest.mark.parametrize('string', ['ace gpq Hy', 'Top Bot', u'あ'])
@pytest.mark.parametrize('size', [11, 30])
def test_text_is_not_clipped(string, size):
    font = FontInfo('serif', FONT_PATH, size)
    drawer = ImageDrawEx(None)
    width, height = drawer.textlinesize(string, font)
    drawer.set_canvas_size(Size(width + MARGIN * 2, height + MARGIN * 2))

    drawer.text((MARGIN, MARGIN), string, font, fill='black')

    assert count_ink(drawer._image) == expected_ink(string, size)


def ink_rows(image):
    """Return the rows holding at least one dark pixel"""
    pixels = image.convert('L')
    return [y for y in range(pixels.height)
            if any(pixels.getpixel((x, y)) < 128
                   for x in range(pixels.width))]


def test_text_with_default_font_is_not_clipped():
    string = 'ace gpq Hy'
    font = FontInfo('serif', None, 11)
    scale_ratio = 2

    reference = Image.new('RGB', (200, 100), 'white')
    ImageDraw.Draw(reference).text((MARGIN, MARGIN), string, fill='black')

    drawer = ImageDrawEx(None, scale_ratio=scale_ratio)
    drawer.set_canvas_size(Size(200, 100))
    drawer.text((MARGIN, MARGIN), string, font, fill='black')

    # every row of the ink must survive the scaling
    expected = len(ink_rows(reference)) * scale_ratio
    assert len(ink_rows(drawer._image)) == expected
