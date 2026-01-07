from parser import parse_file
from extractor import extract_definitions, get_function_metadata
from docstring_generator import generate_baseline_docstring
from coverage import generate_coverage_report

tree = parse_file("example.py")
functions, classes = extract_definitions(tree)

metadata_list = []

for func in functions:
    meta = get_function_metadata(func)
    metadata_list.append(meta)

    if not meta["has_docstring"]:
        print(generate_baseline_docstring(meta))
        print()

report = generate_coverage_report(metadata_list)

print("\n📊 DOCSTRING COVERAGE REPORT")
print(f"Total functions: {report['total_functions']}")

print(f"\nDocumented functions ({report['documented_count']}):")
if report["documented_functions"]:
    for i, name in enumerate(report["documented_functions"], 1):
        print(f"  {i}. {name}")
else:
    print("  None")

print(f"\nUndocumented functions ({report['undocumented_count']}):")
for i, name in enumerate(report["undocumented_functions"], 1):
    print(f"  {i}. {name}")

print(f"\nCoverage: {report['coverage_percent']}%")

