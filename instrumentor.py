import ast
from extractor import get_function_metadata
from generator import generate_docstring


def instrument_ast(tree: ast.AST, style: str = "google") -> ast.AST:
    """
    Insert generated docstrings into the AST for undocumented functions.
    """
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            # Skip already documented functions
            if ast.get_docstring(node):
                continue

            meta = get_function_metadata(node)
            docstring = generate_docstring(meta, style)

            node.body.insert(
                0, ast.Expr(value=ast.Constant(docstring))
            )

    return tree


def instrument_tree(tree, metadata=None, style="google"):
    """
    Wrapper used by app.py.
    Metadata is ignored (kept for compatibility).
    """
    return instrument_ast(tree, style)


def generate_instrumented_code(tree):
    """
    Convert instrumented AST back to source code.
    Uses built-in ast.unparse (no external dependency).
    """
    return ast.unparse(tree)
