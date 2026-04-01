from __future__ import annotations

import argparse
from pathlib import Path

from .guide_design import find_guides
from .utils import read_fasta, write_csv


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Simple CRISPR guide finder for FASTA sequences")
    parser.add_argument("--fasta", required=True, help="Input FASTA file")
    parser.add_argument("--output", default="guides.csv", help="Output CSV file")
    parser.add_argument("--top-n", type=int, default=20, help="How many top guides to save")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    fasta_path = Path(args.fasta)
    if not fasta_path.exists():
        raise FileNotFoundError(f"FASTA file not found: {fasta_path}")

    sequence = read_fasta(fasta_path)
    guides = find_guides(sequence)
    rows = [guide.to_dict() for guide in guides[: args.top_n]]
    write_csv(rows, args.output)

    print(f"Loaded sequence length: {len(sequence)}")
    print(f"Found guides: {len(guides)}")
    print(f"Saved top {min(args.top_n, len(guides))} guides to: {args.output}")


if __name__ == "__main__":
    main()
