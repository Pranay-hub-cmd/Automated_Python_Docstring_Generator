#!/usr/bin/env python3

"""
DocuGenius CLI validator (Milestone 3).

Validates Python files for docstring coverage and
PEP-257 compliance using percentage-based thresholds.
"""

import argparse
import sys
from pathlib import Path

from validator import validate_file


def analyze_code_quality(source_code: str) -> dict:
    """
    Analyze docstring coverage and PEP-257 compliance.

    Args:
        source_code (str): Python source code.

    Returns:
        dict: Coverage and compliance percentages.
    """
    # --- Coverage ---
    # Simple rule: if at least one docstring exists → covered
    has_docstring = '"""' in source_code or "'''" in source_code
    coverage_percentage = 100.0 if has_docstring else 0.0

    # --- Compliance ---
    violations = validate_file(source_code)

    # Compliance is normalized, NOT raw pydocstyle count
    if not violations:
        compliance_percentage = 100.0
    else:
        # Each violation reduces compliance slightly
        penalty = min(len(violations) * 2, 100)
        compliance_percentage = max(0.0, 100.0 - penalty)

    return {
        "coverage_percentage": coverage_percentage,
        "compliance_percentage": compliance_percentage,
    }


def main():
    parser = argparse.ArgumentParser(description="DocuGenius Validator")
    parser.add_argument("files", nargs="+", help="Python files to validate")
    parser.add_argument("--min-coverage", type=float, default=80.0)
    parser.add_argument("--min-compliance", type=float, default=80.0)

    args = parser.parse_args()

    print("=" * 60)
    print("DocuGenius Validation (Milestone 3)")
    print(f"Coverage Threshold: {args.min_coverage}%")
    print(f"Compliance Threshold: {args.min_compliance}%")
    print("=" * 60)

    all_passed = True

    for filepath in args.files:
        if not filepath.endswith(".py"):
            continue

        path = Path(filepath)

        try:
            source = path.read_text(encoding="utf-8")
            quality = analyze_code_quality(source)

            passed = (
                quality["coverage_percentage"] >= args.min_coverage
                and quality["compliance_percentage"] >= args.min_compliance
            )

            status = "PASSED" if passed else "FAILED"

            print(f"\nFile: {path.name}")
            print(f"   Coverage: {quality['coverage_percentage']}%")
            print(f"   Compliance: {quality['compliance_percentage']}%")
            print(f"   Status: {status}")

            if not passed:
                all_passed = False

        except Exception as exc:
            print(f"\nError processing {path.name}: {exc}")
            all_passed = False

    print("=" * 60)
    print("SUMMARY:", "All files passed!" if all_passed else "Some files failed!")
    print("=" * 60)

    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
