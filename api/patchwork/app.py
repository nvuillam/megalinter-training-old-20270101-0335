"""Patchwork API: lists the open pull requests of a repository and suggests reviewers."""
import json
import os
import sys

from .db import find_pull_requests
from .scoring import suggest_reviewers


def handle_request(repo, author=None):
    if author == None:
        author = "unknown"
    pulls = find_pull_requests(repo)
    return json.dumps({"repo": repo, "suggestions": suggest_reviewers(pulls, author)})


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: python -m patchwork.app <owner/repository>")
    print(handle_request(sys.argv[1]))
