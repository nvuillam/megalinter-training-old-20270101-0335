"""Tests of the code host client."""

import importlib
import sys
import types


def import_client(monkeypatch, requests):
    """Import the client with a stand-in for requests, not installed for tests."""
    monkeypatch.setitem(sys.modules, "requests", requests)
    monkeypatch.delitem(sys.modules, "patchwork.github_client", raising=False)
    return importlib.import_module("patchwork.github_client")


def test_reading_pull_requests_gives_up_after_a_delay(monkeypatch):
    """A code host that does not answer does not block the API for ever."""
    calls = []

    def get(url, **options):
        calls.append(options)
        return types.SimpleNamespace(json=lambda: [url])

    client = import_client(monkeypatch, types.SimpleNamespace(get=get))
    monkeypatch.setenv("PATCHWORK_API_KEY", "test-key")

    assert client.open_pull_requests("octo/demo")
    assert calls[0]["timeout"] == 10


def test_api_key_comes_from_the_environment(monkeypatch):
    """The key sent to the code host is the one of the environment."""
    calls = []

    def get(_url, **options):
        calls.append(options)
        return types.SimpleNamespace(json=list)

    client = import_client(monkeypatch, types.SimpleNamespace(get=get))
    monkeypatch.setenv("PATCHWORK_API_KEY", "test-key")
    client.open_pull_requests("octo/demo")

    assert calls[0]["headers"] == {"Authorization": "Bearer test-key"}


def test_backup_reviewer_is_one_of_the_reviewers(monkeypatch):
    """The backup reviewer is picked among the given people."""
    client = import_client(monkeypatch, types.SimpleNamespace())

    assert client.pick_backup_reviewer(["maya", "ravi"]) in {"maya", "ravi"}
