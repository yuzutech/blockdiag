blockdiag
=========

blockdiag generates block diagram images from a text description. Write the nodes and the arrows between them,
blockdiag places them on a grid and draws the image as SVG, PNG or PDF.

.. diagram::

   blockdiag {
     browser -> "load balancer" -> web01, web02;
     web01, web02 -> database;

     database [shape = flowchart.database];
   }

This documentation covers `yuzutech/blockdiag <https://github.com/yuzutech/blockdiag>`_, a maintained fork of the
original blockdiag by Takeshi Komiya. It runs on the current versions of Python and Pillow, and is released as a
single native binary that also renders sequence, activity, network, packet and rack diagrams.
Every diagram of these pages is rendered by blockdiag when the documentation is built.

.. toctree::
   :maxdepth: 2

   install
   usage
   syntax
   shapes
   other-diagrams

.. toctree::
   :maxdepth: 1

   changes
