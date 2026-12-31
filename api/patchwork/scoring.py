"""Reviewer scoring: the people who reviewed a repository most often come first."""


def suggest_reviewers(pulls: list, author: str, count: int = 3) -> list[str]:
    scores: dict[str, int] = {}
    for pull in pulls:
        reviewer = pull[2]
        if reviewer != author:
            scores[reviewer] = scores.get(reviewer, 0) + 1
    return sorted(scores, key=lambda name: scores[name], reverse=True)[:count]


def review_label(count: int) -> str:
    return f"Reviews: {count}"
