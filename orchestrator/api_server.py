from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .review_core import generate_ai_review
from .github_integration import get_pr_details


class ReviewRequest(BaseModel):
    repo: str
    pr_number: int
    title: str | None = None
    description: str | None = None
    diff: str | None = None


app = FastAPI(title="PR AI Review Bot")
request_counter: int = 0
MAX_REQUESTS: int = 20

@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "pr-ai-review-bot"}


@app.post("/reviews/from-payload")
def review_from_payload(request: ReviewRequest) -> dict:
    global request_counter
    request_counter += 1
    if request_counter > MAX_REQUESTS:
        raise HTTPException(status_code=429, detail="Too many review requests")

    if not request.title and not request.diff:
        raise HTTPException(status_code=400, detail="title or diff must be provided")
    result = generate_ai_review(
        title=request.title,
        description=request.description,
        diff=request.diff,
    )
    return {"review": result}


@app.get("/reviews/from-github")
def review_from_github(repo: str, pr_number: int) -> dict:
    pr = get_pr_details(repo=repo, pr_number=pr_number)
    result = generate_ai_review(
        title=pr.title,
        description=pr.description,
        diff=pr.diff,
    )
    return {"review": result, "source": "mock-github"}
