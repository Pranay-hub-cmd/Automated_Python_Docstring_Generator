import ast

def extract_definitions(tree):
    """
    Extract function and class definitions from AST.
    """
    functions = []
    classes = []

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            functions.append(node)
        elif isinstance(node, ast.ClassDef):
            classes.append(node)

    return functions, classes
def get_function_metadata(func):
    """
    Extract metadata from a function node.
    """
    params = []
    for arg in func.args.args:
        params.append(arg.arg)

    return {
        "name": func.name,
        "params": params,
        "has_docstring": ast.get_docstring(func) is not None
    }
