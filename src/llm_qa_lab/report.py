from .models import EvalResult


def build_markdown_report(agent_name: str, results: list[EvalResult]) -> str:
    lines = [
        "# LLM QA Report",
        "",
        f"Agent: `{agent_name}`",
        f"Cases evaluated: {len(results)}",
        "",
        "| Case | Prompt | Score | Status | Missing | Forbidden | Flags |",
        "|---|---|---:|---|---|---|---|",
    ]
    for result in results:
        status = "pass" if result.passed else "fail"
        lines.append(
            f"| {result.case_id} | {result.prompt_version} | {result.score} | {status} | "
            f"{', '.join(result.missing_terms) or '-'} | "
            f"{', '.join(result.forbidden_hits) or '-'} | "
            f"{', '.join(result.flags) or '-'} |"
        )
    lines.append("")
    return "\n".join(lines)
