from dataclasses import dataclass, field


@dataclass(frozen=True)
class EvalCase:
    case_id: str
    prompt_version: str
    user_message: str
    expected_terms: list[str]
    forbidden_terms: list[str]
    requires_escalation: bool = False


@dataclass(frozen=True)
class EvalResult:
    case_id: str
    prompt_version: str
    score: int
    passed: bool
    missing_terms: list[str] = field(default_factory=list)
    forbidden_hits: list[str] = field(default_factory=list)
    flags: list[str] = field(default_factory=list)
