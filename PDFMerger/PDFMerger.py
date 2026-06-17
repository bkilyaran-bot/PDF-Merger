#!/usr/bin/env python3
"""Merge multiple PDF files into a single PDF."""

import sys
import argparse
from pathlib import Path

try:
    from pypdf import PdfWriter, PdfReader
except ImportError:
    print("pypdf is not installed. Run: pip install pypdf")
    sys.exit(1)


def merge_pdfs(input_files: list[str], output_file: str) -> None:
    writer = PdfWriter()

    for path in input_files:
        p = Path(path)
        if not p.exists():
            print(f"Error: file not found: {path}")
            sys.exit(1)
        if p.suffix.lower() != ".pdf":
            print(f"Warning: {path} does not have a .pdf extension, skipping.")
            continue
        reader = PdfReader(str(p))
        for page in reader.pages:
            writer.add_page(page)
        print(f"  Added {len(reader.pages)} page(s) from {p.name}")

    with open(output_file, "wb") as f:
        writer.write(f)

    total = sum(1 for _ in PdfReader(output_file).pages)
    print(f"\nMerged {len(input_files)} file(s) -> {output_file} ({total} pages total)")


def main():
    parser = argparse.ArgumentParser(description="Merge PDF files into a single PDF.")
    parser.add_argument("inputs", nargs="+", metavar="INPUT", help="PDF files to merge (in order)")
    parser.add_argument("-o", "--output", default=None, metavar="OUTPUT",
                        help="Output file name (default: merged.pdf in the same folder as the first input)")
    args = parser.parse_args()

    if args.output is None:
        first = Path(args.inputs[0])
        output = str(first.parent / "merged.pdf")
    else:
        output = args.output

    print(f"Merging {len(args.inputs)} file(s)...")
    merge_pdfs(args.inputs, output)


if __name__ == "__main__":
    main()
