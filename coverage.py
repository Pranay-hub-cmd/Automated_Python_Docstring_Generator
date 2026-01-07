def generate_coverage_report(metadata):
    total = len(metadata)

    documented_funcs = [m["name"] for m in metadata if m["has_docstring"]]
    undocumented_funcs = [m["name"] for m in metadata if not m["has_docstring"]]

    documented_count = len(documented_funcs)
    coverage_percent = round((documented_count / total) * 100, 2) if total else 0

    return {
        "total_functions": total,
        "documented_count": documented_count,
        "undocumented_count": len(undocumented_funcs),
        "documented_functions": documented_funcs,
        "undocumented_functions": undocumented_funcs,
        "coverage_percent": coverage_percent
    }
