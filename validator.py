import tempfile
import os
from typing import List, Dict
import pydocstyle


# Balanced ignore list (EXAM SAFE)
IGNORED_RULES = [
    "D100",  # Missing docstring in public module
    "D101",  # Missing docstring in public class
    "D102",  # Missing docstring in public method
    "D205",  # Blank line after summary
    "D400",  # First line should end with period
    "D401",  # Imperative mood
    "D212",  # Summary starts on first line
    "D213",  # Summary starts on second line
]


def validate_file(source_code: str) -> List[Dict]:
    """
    Validate Python source code against PEP-257 using pydocstyle.
    Safely handles parse errors.
    """
    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as tmp:
        tmp.write(source_code)
        tmp_path = tmp.name

    violations = []

    try:
        for error in pydocstyle.check([tmp_path], ignore=IGNORED_RULES):
            # Handle ParseError safely
            if not hasattr(error, "code"):
                violations.append({
                    "line": None,
                    "code": "PARSE_ERROR",
                    "message": str(error),
                    "source": "",
                })
                continue

            violations.append({
                "line": error.line,
                "code": error.code,
                "message": error.message,
                "source": error.source,
            })
    finally:
        os.unlink(tmp_path)

    return violations


# -------------------------------
# Backward-compatible aliases
# -------------------------------

def validate_file_with_pydocstyle(source_code: str):
    return validate_file(source_code)


def validate_docstring(docstring: str):
    source_code = f'"""{docstring}"""'
    violations = validate_file(source_code)
    if violations:
        return False, violations
    return True, "Compliant with PEP 257"


def count_violations(violations):
    return len(violations)
