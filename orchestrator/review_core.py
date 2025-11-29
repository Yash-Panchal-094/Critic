from dataclasses import dataclass
from typing import Optional
from shared.logger import get_logger
from shared.settings import MODEL_NAME, MAX_TOKENS

logger = get_logger(__name__)


@dataclass
class ReviewContext:
    title: str
    description: str
    diff: str


def _score_diff_length(diff: str) -> str:
    length = len(diff)
    if length <= 100:
        return "small change"
    if length <= 500:
        return "medium-sized change"
    return "large change"


def generate_ai_review(
    title: Optional[str], description: Optional[str], diff: Optional[str]
) -> str:
    title = title or "Untitled pull request"
    description = description or "No description provided."
    diff = diff or ""

    change_size = _score_diff_length(diff)
    logger.info("Generating review using model=%s, tokens=%d", MODEL_NAME, MAX_TOKENS)

    suggestions = []
    if "fix" in title.lower():
        suggestions.append("Verify that there are tests covering the bug fix.")
    if "refactor" in title.lower():
        suggestions.append("Check that behavior is unchanged after refactor.")
    if not diff:
        suggestions.append("Diff content is missing. Cannot inspect code changes.")

    summary = (
        f"PR title: {title}. This appears to be a {change_size}. "
        f"Description: {description}"
    )
    extra = " ".join(suggestions) or "No specific issues detected from metadata only."
    return f"{summary} Suggestions: {extra}"

