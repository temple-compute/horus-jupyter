# Copyright (C) 2026 Temple Compute
# Licensed under the MIT License. See LICENSE for details.
"""
Check the installed distribution is horus-jupyter and its entry points load.
"""

from importlib.metadata import distribution


def test_distribution_entry_points_load_from_horus_jupyter() -> None:
    """Every ``horus.*`` entry point lives in the ``horus_jupyter`` package."""
    eps = [
        ep
        for ep in distribution("horus-jupyter").entry_points
        if ep.group.startswith("horus.")
    ]
    assert eps
    for ep in eps:
        assert ep.value.split(".")[0] == "horus_jupyter"
        ep.load()
