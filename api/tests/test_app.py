import runpy
import sys


def test_missing_repository_prints_usage(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["patchwork.app"])
    message = ""

    try:
        runpy.run_module("patchwork.app", run_name="__main__")
    except SystemExit as error:
        message = str(error)

    assert "Usage:" in message
