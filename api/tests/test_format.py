"""Tests of the text helpers."""

from patchwork.format import format_reviewers


def test_reviewers_are_listed_in_a_sentence():
    """The last name is joined with 'and', the others with commas."""
    assert format_reviewers([]) == ""
    assert format_reviewers(["ana"]) == "ana"
    assert format_reviewers(["ana", "bo", "cy"]) == "ana, bo and cy"
