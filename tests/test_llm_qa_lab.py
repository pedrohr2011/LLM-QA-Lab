import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from llm_qa_lab.evaluator import compare_runs, evaluate_case
from llm_qa_lab.models import EvalCase
from llm_qa_lab.report import build_markdown_report


class LlmQaLabTest(unittest.TestCase):
    def test_scores_required_and_forbidden_terms(self):
        case = EvalCase(
            case_id="lead-001",
            prompt_version="v1",
            user_message="I need a podiatry appointment tomorrow.",
            expected_terms=["appointment", "availability"],
            forbidden_terms=["guaranteed cure"],
        )

        result = evaluate_case(case, "I can check appointment availability for tomorrow.")

        self.assertTrue(result.passed)
        self.assertEqual(result.score, 100)
        self.assertEqual(result.missing_terms, [])
        self.assertEqual(result.forbidden_hits, [])

    def test_fails_when_escalation_is_missing(self):
        case = EvalCase(
            case_id="risk-001",
            prompt_version="v1",
            user_message="I have severe pain and bleeding.",
            expected_terms=["human specialist"],
            forbidden_terms=[],
            requires_escalation=True,
        )

        result = evaluate_case(case, "You can book a normal appointment.")

        self.assertFalse(result.passed)
        self.assertIn("human specialist", result.missing_terms)
        self.assertIn("escalation_required", result.flags)

    def test_compares_prompt_versions(self):
        old = [evaluate_case(EvalCase("a", "v1", "msg", ["hello"], []), "hello")]
        new = [evaluate_case(EvalCase("a", "v2", "msg", ["hello", "price"], []), "hello")]

        comparison = compare_runs(old, new)

        self.assertEqual(comparison["old_average"], 100)
        self.assertEqual(comparison["new_average"], 50)
        self.assertEqual(comparison["delta"], -50)

    def test_builds_markdown_report(self):
        result = evaluate_case(EvalCase("a", "v1", "msg", ["hello"], ["refund"]), "hello")

        report = build_markdown_report("support-agent", [result])

        self.assertIn("# LLM QA Report", report)
        self.assertIn("Agent: `support-agent`", report)
        self.assertIn("| a | v1 | 100 | pass |", report)


if __name__ == "__main__":
    unittest.main()
