from typing import Dict, List


def generate_coverage_report(analysis: Dict, title: str) -> str:
    """
    Generate formatted coverage report.
    """
    return f"""
{title}
{'=' * len(title)}

Functions:
  Total: {analysis['total_functions']}
  Documented: {analysis['documented_functions']}
  Undocumented: {len(analysis['undocumented_functions'])}
  Undocumented list: {', '.join(analysis['undocumented_functions']) or 'None'}

Classes:
  Total: {analysis['total_classes']}
  Documented: {analysis['documented_classes']}
  Undocumented: {len(analysis['undocumented_classes'])}
  Undocumented list: {', '.join(analysis['undocumented_classes']) or 'None'}

Overall Coverage: {analysis['coverage_percentage']}%
"""


def generate_compliance_report(violations: List[dict], title: str) -> str:
    """
    Generate formatted PEP-257 compliance report.
    """
    if not violations:
        return f"""
{title}
{'=' * len(title)}

✅ No PEP-257 violations found.
"""

    report = f"""
{title}
{'=' * len(title)}

Found {len(violations)} PEP-257 violations:
"""

    for i, v in enumerate(violations, 1):
        report += f"\n{i}. {v['message']}"

    return report
