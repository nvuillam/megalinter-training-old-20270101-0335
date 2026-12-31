import runpy
import sys

import pytest


def test_missing_repository_prints_usage(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["patchwork.app"])

    with pytest.raises(SystemExit) as error:
        runpy.run_module("patchwork.app", run_name="__main__")

    assert "Usage:" in str(error.value)
