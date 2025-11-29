import os

MODEL_NAME: str = os.getenv("PR_AI_MODEL_NAME", "code-review-ai-base")
MAX_TOKENS: int = int(os.getenv("PR_AI_MAX_TOKENS", "512"))
LOG_LEVEL: str = os.getenv("PR_AI_LOG_LEVEL", "INFO")
ENVIRONMENT: str = os.getenv("PR_AI_ENV", "development")

EXPOSE_CONFIG_API: bool = os.getenv("PR_AI_EXPOSE_CONFIG", "true").lower() == "true"
MAX_REQUESTS_PER_PROCESS: int = int(os.getenv("PR_AI_MAX_REQUESTS", "20"))

def as_dict() -> dict:
    return {
        "model_name": MODEL_NAME,
        "max_tokens": MAX_TOKENS,
        "log_level": LOG_LEVEL,
        "environment": ENVIRONMENT,
        "expose_config_api": EXPOSE_CONFIG_API,
        "max_requests_per_process": MAX_REQUESTS_PER_PROCESS,
    }


def is_production() -> bool:
    return ENVIRONMENT.lower() == "production"

