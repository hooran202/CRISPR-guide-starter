from __future__ import annotations

from dataclasses import dataclass, asdict

from .utils import reverse_complement

GUIDE_LENGTH = 20
VALID_BASES = set("ACGTN")


@dataclass
class GuideCandidate:
    guide: str
    pam: str
    position: int
    strand: str
    gc_percent: float
    has_poly_t: bool
    longest_homopolymer: int
    score: int
    passed_basic_filters: bool

    def to_dict(self) -> dict:
        return asdict(self)


def gc_content(seq: str) -> float:
    if not seq:
        return 0.0
    gc_count = sum(1 for base in seq if base in {"G", "C"})
    return round((gc_count / len(seq)) * 100, 2)


def longest_homopolymer_run(seq: str) -> int:
    if not seq:
        return 0

    longest = 1
    current = 1
    for idx in range(1, len(seq)):
        if seq[idx] == seq[idx - 1]:
            current += 1
            longest = max(longest, current)
        else:
            current = 1
    return longest


def is_ngg(pam: str) -> bool:
    return len(pam) == 3 and pam[1:] == "GG" and all(base in VALID_BASES for base in pam)


def basic_score(guide: str) -> tuple[int, bool, bool, int, float]:
    gc = gc_content(guide)
    poly_t = "TTTT" in guide
    homopolymer = longest_homopolymer_run(guide)

    score = 0
    if 40 <= gc <= 60:
        score += 30
    elif 35 <= gc <= 65:
        score += 15

    if not poly_t:
        score += 15

    if homopolymer <= 3:
        score += 15
    elif homopolymer == 4:
        score += 5

    passed = (35 <= gc <= 65) and (not poly_t) and (homopolymer <= 4)
    return score, passed, poly_t, homopolymer, gc


def find_guides(sequence: str, include_reverse: bool = True) -> list[GuideCandidate]:
    sequence = sequence.upper().replace(" ", "").replace("\n", "")
    candidates: list[GuideCandidate] = []

    for index in range(GUIDE_LENGTH, len(sequence) - 2):
        pam = sequence[index:index + 3]
        if not is_ngg(pam):
            continue

        guide = sequence[index - GUIDE_LENGTH:index]
        if len(guide) != GUIDE_LENGTH or any(base not in VALID_BASES for base in guide):
            continue

        score, passed, poly_t, homopolymer, gc = basic_score(guide)
        candidates.append(
            GuideCandidate(
                guide=guide,
                pam=pam,
                position=index - GUIDE_LENGTH,
                strand="+",
                gc_percent=gc,
                has_poly_t=poly_t,
                longest_homopolymer=homopolymer,
                score=score,
                passed_basic_filters=passed,
            )
        )

    if include_reverse:
        rc = reverse_complement(sequence)
        rc_candidates = find_guides(rc, include_reverse=False)
        for item in rc_candidates:
            item.strand = "-"
        candidates.extend(rc_candidates)

    candidates.sort(key=lambda guide: (guide.passed_basic_filters, guide.score, -guide.position), reverse=True)
    return candidates
