"""Tests of the suggestion cache."""

import importlib
import sys
import types


def import_cache(monkeypatch, yaml):
    """Import the cache with a stand-in for PyYAML, which the tests do not install."""
    monkeypatch.setitem(sys.modules, "yaml", yaml)
    monkeypatch.delitem(sys.modules, "patchwork.cache", raising=False)
    return importlib.import_module("patchwork.cache")


def test_rules_are_loaded_without_building_objects(tmp_path, monkeypatch):
    """A rules file is read with the safe loader only."""
    yaml = types.SimpleNamespace(safe_load=lambda stream: {"read": stream.read()})
    cache = import_cache(monkeypatch, yaml)
    rules = tmp_path / "rules.yml"
    rules.write_text("limit: 3", encoding="utf-8")

    assert cache.load_rules(rules) == {"read": "limit: 3"}


def test_each_author_has_a_cache_key(monkeypatch):
    """Two authors of a repository do not share their suggestions."""
    cache = import_cache(monkeypatch, types.SimpleNamespace())

    assert cache.cache_key("octo/demo", "maya") != cache.cache_key("octo/demo", "ravi")
