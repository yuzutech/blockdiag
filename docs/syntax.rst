Diagram syntax
==============

A diagram is a block of statements between braces, optionally named ``blockdiag`` or ``diagram``. Statements end
with a semicolon.

.. diagram::

   blockdiag {
     // a comment
     A -> B -> C;
     B -> D;
   }

Comments are written ``// ...``, ``# ...`` or ``/* ... */``.

Nodes
-----

A node is created the first time its name appears, in a statement of its own or in an edge. Names holding spaces
or punctuation are written between quotes. Attributes are given between brackets.

.. diagram::

   blockdiag {
     A [label = "Hello"];
     "second node" [color = "#ffe0b2"];
     A -> "second node" -> C;

     C [label = "two\nlines", textcolor = red];
   }

Several nodes can share the same attributes: ``A, B, C [color = pink];``.

.. list-table:: Node attributes
   :header-rows: 1
   :widths: 25 75

   * - Attribute
     - Value
   * - ``label``
     - Text of the node, its name by default. ``\n`` starts a new line; a text between triple quotes
       (``"""``) can span several lines.
   * - ``shape``
     - Shape of the node, ``box`` by default. See :doc:`shapes`.
   * - ``color``
     - Background color: a color name (``red``), or a hexadecimal code (``"#ff0000"``).
   * - ``textcolor``, ``linecolor``
     - Color of the text and of the outline.
   * - ``style``
     - Style of the outline: ``solid``, ``dotted``, ``dashed``, ``none``, or a dash pattern such as ``"3,3"``.
   * - ``width``, ``height``
     - Size of the node, in pixels.
   * - ``colwidth``, ``colheight``
     - Number of grid columns and rows the node spans.
   * - ``fontsize``, ``fontfamily``
     - Size and family of the font. See :ref:`fontmap <fontmap>`.
   * - ``rotate``
     - Angle of the label, in degrees, for example ``90`` or ``270``.
   * - ``label_orientation``
     - ``horizontal`` (default) or ``vertical``.
   * - ``stacked``
     - Draw the node as a stack of nodes.
   * - ``numbered``
     - Number shown in a badge at the corner of the node.
   * - ``icon``, ``background``
     - Image shown beside the label, or behind it: a URL or the path of a file.
       Ignored with ``--no-external-images``.
   * - ``href``
     - Link of the node, in SVG images.
   * - ``description``
     - Description of the node, used by the docutils directive to build a table.
   * - ``class``
     - Name of a :ref:`class <classes>`.
   * - ``group``
     - Name of the :ref:`group <groups>` the node belongs to.

.. diagram::

   blockdiag {
     A [stacked];
     B [numbered = 1];
     C [style = dashed, linecolor = blue];
     D [width = 192, height = 64];
     E [rotate = 270, height = 96];

     A -> B -> C;
     D -> E;
   }

Edges
-----

An edge links two nodes. Its operator gives the direction of the arrow.

.. diagram::

   blockdiag {
     A -> B;
     C <- D;
     E <-> F;
     G -- H;
   }

Edges can be chained, and can start from or end at several nodes:

.. diagram::

   blockdiag {
     A -> B -> C;
     A -> D, E -> F;
   }

.. list-table:: Edge attributes
   :header-rows: 1
   :widths: 25 75

   * - Attribute
     - Value
   * - ``label``
     - Text shown on the edge.
   * - ``color``, ``textcolor``
     - Color of the line and of the label.
   * - ``style``
     - ``solid``, ``dotted``, ``dashed``, ``none``, or a dash pattern such as ``"3,3"``.
   * - ``thick``
     - Draw a thick line.
   * - ``dir``
     - Direction of the arrow: ``forward``, ``back``, ``both`` or ``none``.
   * - ``hstyle``
     - Style of the arrow head: ``generalization``, ``composition``, ``aggregation``, or the cardinality of a
       relation: ``oneone``, ``onemany``, ``manyone``, ``manymany``.
   * - ``folded``
     - Start a new row with the target node, instead of placing it on the right.
   * - ``fontsize``, ``fontfamily``
     - Size and family of the font of the label.
   * - ``description``
     - Description of the edge, used by the docutils directive.
   * - ``class``
     - Name of a :ref:`class <classes>`.

.. diagram::

   blockdiag {
     A -> B [label = "call", color = red];
     B -> C [style = dashed, thick];
     C -> D [hstyle = generalization];
     D -> E [folded];
     E -> F [hstyle = onemany];
   }

.. _groups:

Groups
------

A group gathers nodes in a colored area. Groups can be nested.

.. diagram::

   blockdiag {
     client -> web -> database;

     group {
       label = "internal network";
       color = "#c8e6c9";

       web;
       database;
     }
   }

A node can also join a group with its ``group`` attribute: give the group a name, ``group backend { ... }``,
then write ``A [group = backend];``.

.. list-table:: Group attributes
   :header-rows: 1
   :widths: 25 75

   * - Attribute
     - Value
   * - ``label``
     - Text shown above the group.
   * - ``color``
     - Color of the area, or of the outline when the shape is ``line``.
   * - ``shape``
     - ``box`` (default), a filled area, or ``line``, an outline.
   * - ``style``
     - Style of the outline of a ``line`` group: ``solid``, ``dotted``, ``dashed``, or a dash pattern.
   * - ``orientation``
     - ``landscape`` or ``portrait``: direction in which the nodes of the group are laid out.
   * - ``textcolor``, ``fontsize``, ``fontfamily``
     - Color and font of the label.
   * - ``href``
     - Link of the group, in SVG images.

.. diagram::

   blockdiag {
     A -> B -> C -> D;

     group {
       shape = line;
       style = dashed;
       color = "#1565c0";
       orientation = portrait;

       B -> C;
     }
   }

Diagram attributes
------------------

Attributes written directly in the diagram apply to the whole image.

.. diagram::

   blockdiag {
     orientation = portrait;
     default_shape = roundedbox;
     default_node_color = "#e3f2fd";
     default_linecolor = "#1565c0";
     span_height = 24;

     A -> B -> C;
     B -> D;
   }

.. list-table:: Diagram attributes
   :header-rows: 1
   :widths: 30 70

   * - Attribute
     - Value
   * - ``orientation``
     - ``landscape`` (default): the edges go from left to right. ``portrait``: from top to bottom.
   * - ``node_width``, ``node_height``
     - Size of the nodes, 128 and 40 pixels by default.
   * - ``span_width``, ``span_height``
     - Space between the nodes, 64 and 40 pixels by default.
   * - ``default_shape``
     - Shape of the nodes.
   * - ``default_node_color``, ``default_group_color``
     - Background color of the nodes and of the groups.
   * - ``default_linecolor``, ``default_textcolor``
     - Color of the lines and of the texts.
   * - ``default_node_style``
     - Style of the outline of the nodes.
   * - ``default_fontsize``, ``default_fontfamily``
     - Size and family of the font, 11 and ``sansserif`` by default.
   * - ``default_label_orientation``
     - ``horizontal`` or ``vertical``.
   * - ``shadow_style``
     - Shadow of the nodes: ``blur`` (default), ``solid`` or ``none``.
   * - ``shape_namespace``
     - Prefix added to the names of the shapes: with ``shape_namespace = flowchart``, ``shape = input`` selects
       ``flowchart.input``.
   * - ``edge_layout``
     - ``normal`` or ``flowchart``. Experimental.

.. _classes:

Classes
-------

A class names a set of attributes, for the nodes and the edges that share them.

.. diagram::

   blockdiag {
     class important [color = "#ffcdd2", linecolor = "#b71c1c", style = dashed];
     class weak [style = dotted, color = gray];

     A -> B [class = weak];
     B -> C;

     A [class = important];
     C [class = important];
   }

Plugins
-------

A plugin changes the way the nodes are built. Two plugins come with blockdiag.

``autoclass`` gives a class to the nodes whose name ends with ``_`` and the name of the class. The suffix is
removed from the label.

.. diagram::

   blockdiag {
     plugin autoclass;
     class important [color = "#ffcdd2", linecolor = "#b71c1c"];

     A_important -> B -> C_important;
   }

``attributes`` declares new node attributes, which the docutils directive shows in its description table:
``plugin attributes [owner = Owner];`` allows ``A [owner = "team A"];``.
