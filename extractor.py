import ast
import re
from typing import Dict, List


def extract_definitions(tree: ast.AST):
    """
    Extract all function and class definitions from AST.
    """
    functions = []
    classes = []

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            functions.append(node)
        elif isinstance(node, ast.ClassDef):
            classes.append(node)

    return functions, classes


def get_function_metadata(func: ast.FunctionDef) -> Dict:
    """
    Extract detailed metadata from a function node.
    """
    # Parameters
    params = [arg.arg for arg in func.args.args]

    # Docstring
    docstring = ast.get_docstring(func)

    # Return detection
    has_return = any(isinstance(n, ast.Return) for n in ast.walk(func))

    # Raises detection (actual exception names)
    raises = set()
    for n in ast.walk(func):
        if isinstance(n, ast.Raise) and n.exc:
            try:
                exc = ast.unparse(n.exc)
                exc = re.sub(r"\(.*\)", "", exc)  # remove constructor args
                raises.add(exc)
            except Exception:
                pass

    # Yield detection
    is_generator = any(
        isinstance(n, (ast.Yield, ast.YieldFrom))
        for n in ast.walk(func)
    )

    return {
        "name": func.name,
        "params": params,
        "has_docstring": docstring is not None,
        "docstring": docstring,
        "has_return": has_return,
        "raises": list(raises),
        "is_generator": is_generator,
    }
