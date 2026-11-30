Fork of blockdiag
=================

`blockdiag` generates block diagram images from textual description.

.. image:: https://github.com/yuzutech/blockdiag/actions/workflows/main.yml/badge.svg
   :target: https://github.com/yuzutech/blockdiag/actions/workflows/main.yml
   :alt: GitHub Action CI build status

Documentation: https://yuzutech.github.io/blockdiag/

Features
========
* Generate block-diagram from dot like text (basic feature)
* Support multiple languages for node-label (utf-8 only)
* Support Python 3.13+
* Native binaries (see https://github.com/yuzutech/blockdiag/releases)

Install
=======

`blockdiag` is available as a native binary on Linux AMD64 and ARM64 architecture: https://github.com/yuzutech/blockdiag/releases.

The native binaries are built in the `Kroki <https://github.com/yuzutech/kroki/blob/main/tools/blockdiag/Dockerfile>`_ repository
and attached to the release afterwards, so they might be missing for a short time after a new release.

The native binary includes:

* blockdiag
* seqdiag
* actdiag
* packetdiag
* rackdiag
* nwdiag

Use the `--module=` option from the command line to select the corresponding module.

License
=======
Apache License 2.0
