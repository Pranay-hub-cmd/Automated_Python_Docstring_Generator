import ast

def parse_file(file_path):
    """
    Parse a Python file into an AST tree.
    """
    with open(file_path, "r") as f:
        source_code = f.read()
    return ast.parse(source_code)
