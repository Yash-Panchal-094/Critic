from dataclasses import dataclass
from shared.logger import get_logger

logger = get_logger(__name__)


@dataclass
class PullRequestData:
    repo: str
    number: int
    title: str
    description: str
    diff: str

def validate_repo_name(repo: str) -> bool:
    """
    Very basic validation that checks the repo is in 'owner/name' format.
    """
    if not repo:
        return False
    return "/" in repo and not repo.startswith("/") and not repo.endswith("/")



def _mock_diff(number: int) -> str:
    return (
        f"Changed {number} files, updated API endpoints and improved logging. "
        "This is mock diff text used for testing the AI reviewer."
    )


def get_pr_details(repo: str, pr_number: int) -> PullRequestData:
    logger.info("Fetching PR details from mock GitHub: repo=%s, pr=%d", repo, pr_number)

    if not validate_repo_name(repo):
        logger.warning("Invalid repo format provided: %s", repo)
        title = "Invalid repo format"
        description = "Repo name must be in the form 'owner/name'."
        diff = ""
    else:
        title = f"Mock PR #{pr_number} for repo {repo}"
        description = (
            "Automatically generated description for testing PR review flows."
        )
        diff = _mock_diff(pr_number)


    return PullRequestData(
        repo=repo,
        number=pr_number,
        title=title,
        description=description,
        diff=diff,
    )

