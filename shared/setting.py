import os

MODEL_NAME: str = os.getenv("PR_AI_MODEL_NAME", "code-review-ai-base")
MAX_TOKENS: int = int(os.getenv("PR_AI_MAX_TOKENS", "512"))
LOG_LEVEL: str = os.getenv("PR_AI_LOG_LEVEL", "INFO")
ENVIRONMENT: str = os.getenv("PR_AI_ENV", "development")


def as_dict() -> dict:
    return {
        "model_name": MODEL_NAME,
        "max_tokens": MAX_TOKENS,
        "log_level": LOG_LEVEL,
        "environment": ENVIRONMENT,
    }


def is_production() -> bool:
    return ENVIRONMENT.lower() == "production"
