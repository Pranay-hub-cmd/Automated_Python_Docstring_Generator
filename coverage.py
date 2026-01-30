def generate_coverage_report(metadata):
    """
    Generate documentation coverage statistics from function metadata.
    """
    total_functions = len(metadata)

    documented = [m for m in metadata if m.get("has_docstring")]
    undocumented = [m for m in metadata if not m.get("has_docstring")]

    coverage_percent = (
        round((len(documented) / total_functions) * 100, 2)
        if total_functions > 0 else 0
    )

    return {
        "total_functions": total_functions,
        "documented_functions": len(documented),
        "undocumented_functions": len(undocumented),
        "coverage_percent": coverage_percent
    }
