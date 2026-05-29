import argparse
import json
from pathlib import Path

from .evaluator import evaluate_case
from .models import EvalCase
from .report import build_markdown_report


def load_cases(path: Path) -> list[EvalCase]:
    raw_cases = json.loads(path.read_text(encoding="utf-8"))
    return [EvalCase(**item) for item in raw_cases]


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate LLM support answers against deterministic QA cases.")
    parser.add_argument("cases", type=Path)
    parser.add_argument("--answer", required=True)
    parser.add_argument("--agent", default="support-agent")
    parser.add_argument("--report", type=Path, default=Path("llm-qa-report.md"))
    args = parser.parse_args()

    results = [evaluate_case(case, args.answer) for case in load_cases(args.cases)]
    args.report.write_text(build_markdown_report(args.agent, results), encoding="utf-8")
    return 0 if all(result.passed for result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
