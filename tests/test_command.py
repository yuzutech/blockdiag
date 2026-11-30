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
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from blockdiag.command import BlockdiagApp
from tests.utils import TemporaryDirectory


class TestBlockdiagApp(unittest.TestCase):
    def test_app_cleans_up_images(self):
        testdir = os.path.dirname(__file__)
        diagpath = os.path.join(testdir,
                                'diagrams',
                                'background_url_image.diag')
        urlopen_cache = {}

        def cleanup():
            from blockdiag.utils import images
            urlopen_cache.update(images.urlopen_cache)

        try:
            tmpdir = TemporaryDirectory()
            fd, tmpfile = tmpdir.mkstemp()
            os.close(fd)

            args = ['-T', 'SVG', '-o', tmpfile, diagpath]
            app = BlockdiagApp()
            app.register_cleanup_handler(cleanup)  # to get internal state
            app.run(args)

            self.assertTrue(urlopen_cache)  # check images were cached
            for path in urlopen_cache.values():
                self.assertFalse(os.path.exists(path))  # and removed finally
        finally:
            tmpdir.clean()

    def test_app_cleans_up_plugins(self):
        testdir = os.path.dirname(__file__)
        diagpath = os.path.join(testdir,
                                'diagrams',
                                'plugin_autoclass.diag')
        loaded_plugins = []

        def cleanup():
            from blockdiag import plugins
            loaded_plugins.extend(plugins.loaded_plugins)

        try:
            tmpdir = TemporaryDirectory()
            fd, tmpfile = tmpdir.mkstemp()
            os.close(fd)

            args = ['-T', 'SVG', '-o', tmpfile, diagpath]
            app = BlockdiagApp()
            app.register_cleanup_handler(cleanup)  # to get internal state
            app.run(args)

            from blockdiag import plugins
            self.assertTrue(loaded_plugins)  # check plugins were loaded
            self.assertFalse(plugins.loaded_plugins)  # and unloaded finally
        finally:
            tmpdir.clean()

    def test_app_does_not_read_external_images_when_disabled(self):
        testdir = os.path.dirname(__file__)
        opened = []

        def urlopen(url, *args, **kwargs):
            opened.append(url)
            raise IOError

        for diagram in ('background_url_image.diag',
                        'background_url_local.diag',
                        'node_icon.diag'):
            diagpath = os.path.join(testdir, 'diagrams', diagram)
            try:
                tmpdir = TemporaryDirectory()
                fd, tmpfile = tmpdir.mkstemp()
                os.close(fd)

                args = ['-T', 'SVG', '--no-external-images',
                        '-o', tmpfile, diagpath]
                with patch('urllib.request.urlopen', urlopen):
                    self.assertEqual(0, BlockdiagApp().run(args))

                self.assertEqual([], opened)
                with open(tmpfile) as svg:
                    self.assertNotIn('<image', svg.read())
            finally:
                tmpdir.clean()

    def test_app_generates_valid_svg_from_control_characters(self):
        try:
            tmpdir = TemporaryDirectory()
            fd, diagpath = tmpdir.mkstemp()
            os.write(fd, b'blockdiag { A [label = "x\x01y\x1fz"]; }')
            os.close(fd)
            fd, tmpfile = tmpdir.mkstemp()
            os.close(fd)

            args = ['-T', 'SVG', '-o', tmpfile, diagpath]
            self.assertEqual(0, BlockdiagApp().run(args))

            # characters not allowed in XML are removed
            tree = ElementTree.parse(tmpfile)
            texts = [e.text for e in tree.iter()
                     if e.tag.endswith('}text')]
            self.assertEqual(['xyz'], texts)
        finally:
            tmpdir.clean()

    def test_app_reads_node_icons(self):
        testdir = os.path.dirname(__file__)
        diagpath = os.path.join(testdir, 'diagrams', 'node_icon.diag')
        try:
            tmpdir = TemporaryDirectory()
            fd, tmpfile = tmpdir.mkstemp()
            os.close(fd)

            args = ['-T', 'SVG', '-o', tmpfile, diagpath]
            self.assertEqual(0, BlockdiagApp().run(args))

            # one icon read from a local file, one from an URL
            with open(tmpfile) as svg:
                self.assertEqual(2, svg.read().count('<image'))
        finally:
            tmpdir.clean()

    def test_app_reads_external_images_by_default(self):
        testdir = os.path.dirname(__file__)
        diagpath = os.path.join(testdir, 'diagrams',
                                'background_url_local.diag')
        try:
            tmpdir = TemporaryDirectory()
            fd, tmpfile = tmpdir.mkstemp()
            os.close(fd)

            args = ['-T', 'SVG', '-o', tmpfile, diagpath]
            self.assertEqual(0, BlockdiagApp().run(args))

            with open(tmpfile) as svg:
                self.assertIn('<image', svg.read())
        finally:
            tmpdir.clean()
