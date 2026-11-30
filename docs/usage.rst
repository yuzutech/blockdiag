Command line
============

.. code-block:: console

   $ blockdiag [options] infile

blockdiag reads the diagram from ``infile`` and writes the image next to it: ``blockdiag simple.diag`` writes
``simple.png``.

.. code-block:: console

   $ blockdiag -Tsvg simple.diag               # writes simple.svg
   $ blockdiag -Tsvg -o out/simple.svg simple.diag
   $ blockdiag -Tsvg -o - simple.diag          # writes to the standard output
   $ cat simple.diag | blockdiag -Tsvg -       # reads the standard input, writes to the standard output

Options
-------

``-T TYPE``
   Output format: ``PNG`` (default), ``SVG`` or ``PDF``. PDF needs the ``pdf`` extra.

``-o FILE``
   Write the image to ``FILE``. ``-`` is the standard output.

``-f FONT``, ``--font=FONT``
   Use this TrueType font. Can be given several times: the first font that exists is used.

``--fontmap=FILE``
   Read the fonts of each font family from ``FILE``, see :ref:`fontmap <fontmap>`.

``-c FILE``, ``--config=FILE``
   Read the configuration from ``FILE`` instead of ``~/.blockdiagrc``.

``-a``, ``--antialias``
   Smooth the PNG image: it is drawn twice as large, then reduced.

``--size=WIDTHxHEIGHT``
   Size of the image, for example ``--size=640x480``.

``--no-transparency``
   Give the PNG image a white background instead of a transparent one.

``--nodoctype``
   Do not write the XML declaration and the doctype of the SVG image, to embed it in an HTML page.

``-s``, ``--separate``
   Write one SVG image per group of the diagram, named after the output file: ``simple_1.svg``,
   ``simple_2.svg``... It needs an output file name, so it cannot be used when reading the standard input without
   ``-o``.

``--no-external-images``
   Ignore the ``icon`` and ``background`` images of the nodes, URLs as well as local files. Use it to render
   diagrams you did not write: without it, a diagram can make blockdiag fetch a URL or read a file.

``--module=MODULE``
   Render another type of diagram: ``seqdiag``, ``actdiag``, ``nwdiag``, ``packetdiag`` or ``rackdiag``.
   See :doc:`other-diagrams`.

``--debug``
   Print the traceback of the errors.

``--version``
   Print the version and exit.

blockdiag exits with the status 0 when the image is written, and prints ``ERROR: ...`` on the standard error
and exits with a non-zero status otherwise.

.. _configuration-file:

Configuration file
------------------

blockdiag reads ``~/.blockdiagrc``, or the file given with ``-c``:

.. code-block:: ini

   [blockdiag]
   fontpath = /usr/share/fonts/truetype/dejavu/DejaVuSans.ttf
   antialias = true

``fontpath``
   The font to use, as with ``-f``.

``fontmap``
   The fontmap file to use, as with ``--fontmap``.

``antialias``
   ``true`` enables ``--antialias``.

.. _fontmap:

Fontmap
-------

A fontmap gives the font file of each font family, so that a diagram can use several fonts. The family names are
``serif``, ``sansserif``, ``monospace``, ``fantasy`` and ``cursive``, with an optional ``-bold``, ``-italic`` or
``-oblique`` suffix, and an optional prefix of your choice:

.. code-block:: ini

   [fontmap]
   sansserif = /usr/share/fonts/truetype/dejavu/DejaVuSans.ttf
   sansserif-bold = /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
   monospace = /usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf

   [fontalias]
   title = sansserif-bold

The nodes, edges and groups select a family or an alias with their ``fontfamily`` attribute:

.. code-block:: text

   blockdiag {
     A [fontfamily = "title"];
     B [fontfamily = "monospace"];
   }

The ``default_fontfamily`` attribute of the diagram sets the family of all the elements.
