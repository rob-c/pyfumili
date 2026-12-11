"""Verify pyfumili forwards cleanly to pyminuit.fumili."""

import importlib

def test_shim_forwards() -> None:
    assert importlib.import_module("pyfumili") is importlib.import_module("pyminuit.fumili")
