from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable


def read_fasta(path: str | Path) -> str:
    """Read a FASTA file and return the combined uppercase sequence."""
    lines: list[str] = []
    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith(">"): 
                continue
            lines.append(line)
    return "".join(lines).upper()


def reverse_complement(seq: str) -> str:
    table = str.maketrans("ACGTNacgtn", "TGCANtgcan")
    return seq.translate(table)[::-1].upper()


def write_csv(rows: Iterable[dict], output_path: str | Path) -> None:
    rows = list(rows)
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    if not rows:
        with open(output, "w", newline="", encoding="utf-8") as handle:
            handle.write("")
        return

    fieldnames = list(rows[0].keys())
    with open(output, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
