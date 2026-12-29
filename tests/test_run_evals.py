import unittest
from unittest.mock import call, patch

from pydantic_ai.exceptions import (
    ModelConnectionError,
    ModelHTTPError,
    ModelQuotaExceededError,
    ModelRateLimitError,
    ModelUnavailableError,
)

from app.ai.schemas import Decision
from evals.run_evals import run_pipeline


class RunPipelineTests(unittest.TestCase):
    @patch("evals.run_evals.time.sleep")
    @patch("evals.run_evals.decide")
    def test_retries_connection_error(self, decide, sleep):
        expected = Decision(action="reply", section="other", reply="Hi", reason="Known answer")
        decide.side_effect = [ModelConnectionError("test-model", "connection reset"), expected]

        result = run_pipeline("email")

        self.assertEqual(result, expected)
        self.assertEqual(decide.call_count, 2)
        self.assertEqual(sleep.call_args_list, [call(5)])

    @patch("evals.run_evals.time.sleep")
    @patch("evals.run_evals.decide")
    def test_honors_rate_limit_retry_after(self, decide, sleep):
        expected = Decision(action="reply", section="other", reply="Hi", reason="Known answer")
        decide.side_effect = [
            ModelRateLimitError("test-model", "rate limited", retry_after=12),
            expected,
        ]

        result = run_pipeline("email")

        self.assertEqual(result, expected)
        self.assertEqual(sleep.call_args_list, [call(12)])

    @patch("evals.run_evals.time.sleep")
    @patch("evals.run_evals.decide")
    def test_does_not_retry_exhausted_quota(self, decide, sleep):
        quota_error = ModelHTTPError.for_category(
            ModelQuotaExceededError,
            status_code=429,
            model_name="test-model",
            retry_after=65227,
        )
        decide.side_effect = quota_error

        with self.assertRaises(ModelQuotaExceededError):
            run_pipeline("email")

        decide.assert_called_once_with("email")
        sleep.assert_not_called()

    @patch("evals.run_evals.time.sleep")
    @patch("evals.run_evals.decide")
    def test_does_not_wait_beyond_automatic_retry_limit(self, decide, sleep):
        decide.side_effect = ModelRateLimitError("test-model", "rate limited", retry_after=61)

        with self.assertRaises(ModelRateLimitError):
            run_pipeline("email")

        decide.assert_called_once_with("email")
        sleep.assert_not_called()

    @patch("evals.run_evals.time.sleep")
    @patch("evals.run_evals.decide", side_effect=ValueError("invalid input"))
    def test_does_not_retry_non_transient_errors(self, decide, sleep):
        with self.assertRaisesRegex(ValueError, "invalid input"):
            run_pipeline("email")

        decide.assert_called_once_with("email")
        sleep.assert_not_called()

    @patch("evals.run_evals.time.sleep")
    @patch("evals.run_evals.decide", side_effect=ModelUnavailableError("test-model", "provider overloaded"))
    def test_stops_after_maximum_attempts(self, decide, sleep):
        with self.assertRaises(ModelUnavailableError):
            run_pipeline("email")

        self.assertEqual(decide.call_count, 5)
        self.assertEqual(sleep.call_args_list, [call(5), call(10), call(20), call(40)])


if __name__ == "__main__":
    unittest.main()
