Stingray Notebooks
==================

.. image:: http://mybinder.org/badge.svg 
    :target: http://mybinder.org/repo/StingraySoftware/notebooks

This repository contains Jupyter notebooks with tutorials and
examples of the spectral-timing library
`Stingray <https://github.com/StingraySoftware/stingray>`_!
The main Stingray website is 
`here <http://stingraysoftware.github.io/>`_, 
and the Stingray documentation is hosted at 
`readthedocs <https://stingray.readthedocs.io/>`_.

Click on the above 'launch binder' button to view and run the notebooks on 
a remote server.

Writing a tutorial
==================
The notebooks become pages of the Stingray documentation. The title of each page, and its
entries in the menus, come from the headings of the notebook. So, please follow these rules:

* The first cell is a text cell, and starts with the title: ``# Title``. A sentence or two
  after the title should explain what the tutorial is about.
* Use ``#`` only for the title. Sections start with ``##``, subsections with ``###``, and so on,
  without skipping levels.
* Leave an empty line before each heading, unless it is the first line of the cell.
* Headings are short, and only the first word is capitalized: ``## Rebinning in frequency``, not
  ``## 2. Now Let's Rebin the Spectrum..``.

To check the headings, run::

    python .github/check_headings.py

To show a new notebook in the documentation, add it to one of the lists in the ``docs`` folder of the
`stingray repository <https://github.com/StingraySoftware/stingray>`_.

Copyright
=========
All content © 2015 the authors. The code is distributed under the MIT license.

`Pull requests <https://github.com/StingraySoftware/notebooks/pulls>`_ 
are welcome! If you find a bug, think something could use clarifying, 
or are generally interested in the further development of this project, 
please get in touch via the 
`issues <https://github.com/StingraySoftware/notebooks/issues>`_!
