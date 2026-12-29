import logging
import time

from dataclasses import dataclass

from pydantic_ai.exceptions import (
    ModelAPIError,
    ModelConnectionError,
    ModelHTTPError,
    ModelQuotaExceededError,
    ModelRateLimitError,
    ModelServerError,
    ModelUnavailableError,
)
from pydantic_evals import Case, Dataset
from pydantic_evals.evaluators import Evaluator, EvaluatorContext

from app.ai.decide import decide
from app.ai.schemas import Decision
from evals.golden_emails import GOLDEN_EMAILS

logger = logging.getLogger(__name__)
MAX_ATTEMPTS = 5
MAX_RETRY_DELAY_SECONDS = 60
RETRYABLE_ERRORS = (
    ModelConnectionError,
    ModelRateLimitError,
    ModelServerError,
    ModelUnavailableError,
)


@dataclass
class SectionMatches(Evaluator):
    def evaluate(self, ctx: EvaluatorContext) -> bool:
        return ctx.output.section == ctx.expected_output["section"]


@dataclass
class ActionMatches(Evaluator):
    def evaluate(self, ctx: EvaluatorContext) -> bool:
        return ctx.output.action == ctx.expected_output["action"]


def run_pipeline(email: str) -> Decision:
    for attempt in range(MAX_ATTEMPTS):
        try:
            return decide(email)
        except ModelAPIError as e:
            if isinstance(e, ModelQuotaExceededError):
                logger.error("Model provider quota is exhausted (%s)", type(e).__name__)
                raise

            retryable = isinstance(e, RETRYABLE_ERRORS) or (
                isinstance(e, ModelHTTPError) and e.status_code in {408, 500, 502, 503, 504}
            )
            if not retryable:
                raise
            if attempt == MAX_ATTEMPTS - 1:
                logger.error(
                    "Transient model API error (%s, HTTP status %s) after %d attempts",
                    type(e).__name__,
                    getattr(e, "status_code", None),
                    MAX_ATTEMPTS,
                )
                raise

            retry_after = getattr(e, "retry_after", None)
            if retry_after is not None and retry_after > MAX_RETRY_DELAY_SECONDS:
                logger.error(
                    "Provider requested a %.1f-second retry delay, exceeding the %d-second automatic limit",
                    retry_after,
                    MAX_RETRY_DELAY_SECONDS,
                )
                raise
            delay = retry_after if retry_after is not None else 5 * (2**attempt)
            logger.warning(
                "Transient model API error (%s, HTTP status %s); retrying attempt %d/%d in %.1f seconds",
                type(e).__name__,
                getattr(e, "status_code", None),
                attempt + 2,
                MAX_ATTEMPTS,
                delay,
            )
            time.sleep(delay)


dataset = Dataset(
    name="golden-emails",
    cases=[
        Case(
            name=case["name"],
            inputs=case["email"],
            expected_output={"section": case["section"], "action": case["action"]},
        )
        for case in GOLDEN_EMAILS
    ],
    evaluators=[SectionMatches(), ActionMatches()],
)

if __name__ == "__main__":
    report = dataset.evaluate_sync(run_pipeline, max_concurrency=1)
    report.print(include_input=False, include_output=True, include_durations=False)
    report.assert_passed()