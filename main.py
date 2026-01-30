import sys

from ast_parser import parse_source
from extractor import extract_definitions
from instrumentor import instrument_ast, ast_to_source
from validator import validate_file
from coverage import analyze_coverage
from reports import generate_coverage_report, generate_compliance_report


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <file.py> [google|numpy|reST]")
        sys.exit(1)

    file_path = sys.argv[1]
    style = sys.argv[2] if len(sys.argv) > 2 else "google"

    with open(file_path, "r") as f:
        source = f.read()

    # -------- BEFORE --------
    before_tree = parse_source(source)
    before_coverage = analyze_coverage(source)
    before_violations = validate_file(source)

    print(generate_coverage_report(before_coverage, "BEFORE INSTRUMENTATION"))
    print(generate_compliance_report(before_violations, "PEP-257 (BEFORE)"))

    # -------- INSTRUMENT --------
    instrumented_tree = instrument_ast(before_tree, style)
    instrumented_code = ast_to_source(instrumented_tree)

    # -------- AFTER --------
    after_coverage = analyze_coverage(instrumented_code)
    after_violations = validate_file(instrumented_code)

    print(generate_coverage_report(after_coverage, "AFTER INSTRUMENTATION"))
    print(generate_compliance_report(after_violations, "PEP-257 (AFTER)"))


if __name__ == "__main__":
    main()
