"""Patchwork API: lists the open pull requests and suggests reviewers."""

import json
import sys

from .db import find_pull_requests
from .scoring import suggest_reviewers


def handle_request(repo, author=None, count=3):
    """Return the reviewers suggested for a repository, as JSON."""
    if author is None:
        author = "unknown"
    if count < 0:
        raise ValueError("The number of reviewers cannot be negative")
    pulls = find_pull_requests(repo)
    suggestions = suggest_reviewers(pulls, author, count)
    return json.dumps({"repo": repo, "suggestions": suggestions})


if __name__ == "__main__":
    USAGE = "Usage: python -m patchwork.app <owner/repository> [reviewers]"
    if len(sys.argv) < 2:
        sys.exit(USAGE)
    if len(sys.argv) > 2 and not sys.argv[2].isdecimal():
        sys.exit(USAGE)
    reviewers = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    print(handle_request(sys.argv[1], count=reviewers))
