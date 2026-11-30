Node shapes
===========

The ``shape`` attribute of a node, or the ``default_shape`` attribute of the diagram, selects one of these shapes.

.. diagram::

   blockdiag {
     box [shape = box];
     square [shape = square];
     roundedbox [shape = roundedbox];
     dots [shape = dots];

     circle [shape = circle];
     ellipse [shape = ellipse];
     diamond [shape = diamond];
     minidiamond [shape = minidiamond];

     note [shape = note];
     mail [shape = mail];
     cloud [shape = cloud];
     actor [shape = actor];

     beginpoint [shape = beginpoint];
     endpoint [shape = endpoint];
     textbox [shape = textbox];
     none [shape = none];

     box -> square -> roundedbox -> dots [style = none];
     circle -> ellipse -> diamond -> minidiamond [style = none];
     note -> mail -> cloud -> actor [style = none];
     beginpoint -> endpoint -> textbox -> none [style = none];
   }

``dots`` and ``none`` do not show their label: ``dots`` stands for nodes that are left out, and ``none`` draws
nothing, which is why the last cell of the image is empty. The edges of this diagram are hidden with
``style = none``; they only place the nodes on the grid.

Flowchart shapes
----------------

The shapes of flowcharts are prefixed with ``flowchart.``: ``flowchart.terminator``, ``flowchart.input``,
``flowchart.database``, ``flowchart.loopin`` and ``flowchart.loopout``.

.. diagram::

   blockdiag {
     terminator [shape = flowchart.terminator];
     input [shape = flowchart.input];
     database [shape = flowchart.database];
     loopin [shape = flowchart.loopin];
     loopout [shape = flowchart.loopout];

     terminator -> input -> database [style = none];
     loopin -> loopout [style = none];
   }

Set ``shape_namespace = flowchart`` in the diagram to drop the prefix:

.. diagram::

   blockdiag {
     shape_namespace = flowchart;
     orientation = portrait;

     start [shape = terminator];
     read [shape = input, label = "read the file"];
     store [shape = database];

     start -> read -> store;
   }
