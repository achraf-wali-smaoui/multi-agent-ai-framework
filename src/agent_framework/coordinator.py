"""Filter timestamped specialist proposals and combine their scores."""

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Evidence:
    specialist: str
    issued_at: int
    score: float
    confidence: float


@dataclass(frozen=True)
class Decision:
    action: str
    score: float | None
    contributors: tuple[str, ...]
    rejected: tuple[tuple[str, str], ...]


def combine(packets, now, max_age, threshold=0.2, min_sources=2):
    """Combine available proposals, abstaining on low quorum or weak scores."""
    if any(type(value) is not int for value in (now, max_age, min_sources)):
        raise ValueError("clock, age and quorum must be integers")
    if max_age < 0 or not 0 <= threshold <= 1 or min_sources < 1:
        raise ValueError("invalid policy")
    packets = list(packets)
    names = [p.specialist for p in packets]
    if any(not name for name in names) or len(names) != len(set(names)):
        raise ValueError("specialist identities must be nonempty and unique")
    accepted, rejected = [], []
    for p in packets:
        if type(p.issued_at) is not int:
            rejected.append((p.specialist, "invalid_clock"))
        elif not math.isfinite(p.score) or not math.isfinite(p.confidence):
            rejected.append((p.specialist, "nonfinite"))
        elif p.issued_at > now:
            rejected.append((p.specialist, "future"))
        elif now - p.issued_at > max_age:
            rejected.append((p.specialist, "stale"))
        elif not -1 <= p.score <= 1 or not 0 < p.confidence <= 1:
            rejected.append((p.specialist, "out_of_range"))
        else:
            accepted.append(p)
    if len(accepted) < min_sources:
        return Decision("abstain", None, tuple(p.specialist for p in accepted), tuple(rejected))
    score = math.fsum(p.score * p.confidence for p in accepted) / math.fsum(p.confidence for p in accepted)
    action = "positive" if score > threshold else "negative" if score < -threshold else "abstain"
    return Decision(action, score, tuple(p.specialist for p in accepted), tuple(rejected))
