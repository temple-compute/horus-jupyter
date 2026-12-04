# Copyright (C) 2026 Temple Compute
# Licensed under the MIT License. See LICENSE for details.
"""
Localization for horus_jupyter.

Import ``tr`` (aliased as ``_``) in any module that has user-visible strings::

    from horus_jupyter.i18n import tr as _

    _("Something happened.")
    _("%(n)s item processed", "%(n)s items processed", n=count)
"""

from pathlib import Path

from horus_runtime.i18n import make_translator

tr = make_translator("horus_jupyter", Path(__file__).parent / "locale")
