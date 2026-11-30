Install
=======

Native binary
-------------

The simplest way to run blockdiag is the native binary, available for Linux on AMD64 and ARM64 from the
`releases page <https://github.com/yuzutech/blockdiag/releases>`_. It needs neither Python nor any library.

.. code-block:: console

   $ chmod +x blockdiag-bundle-linux-amd64.bin
   $ echo 'blockdiag { A -> B; }' | ./blockdiag-bundle-linux-amd64.bin -Tsvg -

The binary bundles blockdiag, seqdiag, actdiag, nwdiag, packetdiag and rackdiag: see :doc:`other-diagrams`.
It is built in the `Kroki <https://github.com/yuzutech/kroki/blob/main/tools/blockdiag/Dockerfile>`_ repository and
attached to the release afterwards, so it can be missing for a short time after a new release.

Python package
--------------

blockdiag requires Python 3.13 or newer. Install it from the Git repository:

.. code-block:: console

   $ pip install "blockdiag @ git+https://github.com/yuzutech/blockdiag"

To install a given release, add its tag: ``git+https://github.com/yuzutech/blockdiag@v3.4.3``. The releases up to
3.4.3 also run on older versions of Python.

.. note::

   The ``blockdiag`` package published on PyPI is the original project, not this fork.

Two optional features need extra dependencies:

``pdf``
   PDF output, with `reportlab <https://pypi.org/project/reportlab/>`_.

``rst``
   The ``blockdiag`` directive for `docutils <https://pypi.org/project/docutils/>`_.

.. code-block:: console

   $ pip install "blockdiag[pdf,rst] @ git+https://github.com/yuzutech/blockdiag"

Fonts
-----

blockdiag needs a TrueType font to render the text of PNG and PDF images, and to measure the text of SVG images.
It looks for a few well-known fonts in the font directories of the system. When it does not find one, give it a font
with the ``-f`` option, or in the :ref:`configuration file <configuration-file>`.
