Other diagram types
===================

Five other types of diagrams are built on blockdiag. They share its command line, its output formats and most of
its attributes. They come from three packages, `seqdiag <https://pypi.org/project/seqdiag/>`_,
`actdiag <https://pypi.org/project/actdiag/>`_ and `nwdiag <https://pypi.org/project/nwdiag/>`_ (which also provides
packetdiag and rackdiag).

The native binary bundles them all. With the Python package, install them next to blockdiag:

.. code-block:: console

   $ pip install seqdiag actdiag nwdiag

Select the type of diagram with the ``--module`` option:

.. code-block:: console

   $ blockdiag --module=seqdiag -Tsvg sequence.diag

These packages are no longer released by their original authors. This fork keeps them working: the diagrams of
this page are rendered with the current version of blockdiag when the documentation is built, and the native
binary is built and run on each type of diagram for every change.

Sequence diagrams: seqdiag
--------------------------

.. diagram:: seqdiag

   seqdiag {
     browser -> webserver [label = "GET /index.html"];
     webserver -> database [label = "query"];
     webserver <- database [label = "rows"];
     browser <- webserver [label = "200 OK"];
   }

Activity diagrams: actdiag
--------------------------

.. diagram:: actdiag

   actdiag {
     write -> convert -> image;

     lane user {
       label = "User";
       write [label = "Write the text"];
       image [label = "Get the image"];
     }
     lane actdiag {
       convert [label = "Convert the text"];
     }
   }

Network diagrams: nwdiag
------------------------

.. diagram:: nwdiag

   nwdiag {
     network dmz {
       address = "210.x.x.x/24";

       web01 [address = "210.x.x.1"];
       web02 [address = "210.x.x.2"];
     }
     network internal {
       address = "172.x.x.x/24";

       web01 [address = "172.x.x.1"];
       web02 [address = "172.x.x.2"];
       db01;
     }
   }

Packet diagrams: packetdiag
---------------------------

.. diagram:: packetdiag

   packetdiag {
     colwidth = 32;
     node_height = 72;

     0-15: Source Port;
     16-31: Destination Port;
     32-63: Sequence Number;
     64-95: Acknowledgment Number;
   }

Rack diagrams: rackdiag
-----------------------

.. diagram:: rackdiag

   rackdiag {
     8U;

     1: UPS [2U];
     3: DB Server;
     4: Web Server;
     8: L3 Switch;
   }
