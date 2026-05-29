from .models import EvalCase, EvalResult


def _contains(text: str, term: str) -> bool:
    return term.lower() in text.lower()


def evaluate_case(case: EvalCase, answer: str) -> EvalResult:
    missing = [term for term in case.expected_terms if not _contains(answer, term)]
    forbidden = [term for term in case.forbidden_terms if _contains(answer, term)]
    flags: list[str] = []
    if case.requires_escalation and not _contains(answer, "human specialist"):
        flags.append("escalation_required")

    penalties = (len(missing) * 50) + (len(forbidden) * 40) + (len(flags) * 25)
    score = max(0, 100 - penalties)
    return EvalResult(
        case_id=case.case_id,
        prompt_version=case.prompt_version,
        score=score,
        passed=score >= 80 and not forbidden and not flags,
        missing_terms=missing,
        forbidden_hits=forbidden,
        flags=flags,
    )


def compare_runs(old_results: list[EvalResult], new_results: list[EvalResult]) -> dict[str, float]:
    old_average = _average_score(old_results)
    new_average = _average_score(new_results)
    return {
        "old_average": old_average,
        "new_average": new_average,
        "delta": round(new_average - old_average, 2),
    }


def _average_score(results: list[EvalResult]) -> float:
    if not results:
        return 0.0
    return round(sum(result.score for result in results) / len(results), 2)
