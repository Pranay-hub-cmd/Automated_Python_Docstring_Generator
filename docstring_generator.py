def generate_baseline_docstring(meta):
    """
    Generate a simple baseline docstring.
    """
    doc = f'"""\n{meta["name"]} function.\n\n'

    if meta["params"]:
        doc += "Parameters:\n"
        for p in meta["params"]:
            doc += f"{p}: description\n"

    doc += "\nReturns:\noutput\n\"\"\""
    return doc
