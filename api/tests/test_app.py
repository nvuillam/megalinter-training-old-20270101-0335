"""Tests of the API."""

import json
import runpy
import sys

from patchwork import app


def test_missing_repository_prints_usage(monkeypatch):
    """Without a repository, the command says how to use it."""
    monkeypatch.setattr(sys, "argv", ["patchwork.app"])
    message = ""

    try:
        runpy.run_module("patchwork.app", run_name="__main__")
    except SystemExit as error:
        message = str(error)

    assert "Usage:" in message


def test_number_of_reviewers_can_be_chosen(monkeypatch):
    """The API suggests three reviewers unless the caller asks for another number."""
    pulls = [(n, "Change", name) for n, name in enumerate("abcde")]
    monkeypatch.setattr(app, "find_pull_requests", lambda repo: pulls)

    def suggested(**options):
        return json.loads(app.handle_request("octo/demo", **options))["suggestions"]

    assert suggested() == ["a", "b", "c"]
    assert suggested(count=1) == ["a"]
    assert suggested(count=5) == ["a", "b", "c", "d", "e"]
    assert not suggested(count=0)
    message = ""
    try:
        suggested(count=-1)
    except ValueError as error:
        message = str(error)
    assert "negative" in message


def test_request_without_author_is_from_an_unknown_one(monkeypatch):
    """A caller who does not give an author is treated as "unknown"."""
    pulls = [(1, "Change", "unknown"), (2, "Change", "maya")]
    monkeypatch.setattr(app, "find_pull_requests", lambda repo: pulls)

    assert json.loads(app.handle_request("octo/demo"))["suggestions"] == ["maya"]
