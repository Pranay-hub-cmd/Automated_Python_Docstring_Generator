def generate_docstring(meta: dict, style: str = "google") -> str:
    """
    Generate a docstring in Google / NumPy / reST style.
    """
    name = meta["name"].replace("_", " ").capitalize()
    params = meta["params"]
    raises = meta["raises"]
    is_generator = meta["is_generator"]
    has_return = meta["has_return"]

    lines = [f'{name} function.', ""]

    # ---------- PARAMETERS ----------
    if params:
        if style == "google":
            lines.append("Args:")
            for p in params:
                lines.append(f"    {p}: description")
            lines.append("")

        elif style == "numpy":
            lines.append("Parameters")
            lines.append("----------")
            for p in params:
                lines.append(f"{p} : type")
                lines.append("    description")
            lines.append("")

        elif style == "reST":
            for p in params:
                lines.append(f":param {p}: description")
            lines.append("")

    # ---------- YIELDS / RETURNS ----------
    if is_generator:
        if style == "google":
            lines.append("Yields:")
            lines.append("    value: description\n")

        elif style == "numpy":
            lines.append("Yields")
            lines.append("------")
            lines.append("value")
            lines.append("    description\n")

        elif style == "reST":
            lines.append(":yields: value description\n")

    elif has_return:
        if style == "google":
            lines.append("Returns:")
            lines.append("    value\n")

        elif style == "numpy":
            lines.append("Returns")
            lines.append("-------")
            lines.append("value\n")

        elif style == "reST":
            lines.append(":return: value\n")

    # ---------- RAISES ----------
    if raises:
        if style == "google":
            lines.append("Raises:")
            for r in raises:
                lines.append(f"    {r}: description")
            lines.append("")

        elif style == "numpy":
            lines.append("Raises")
            lines.append("------")
            for r in raises:
                lines.append(r)
                lines.append("    description")
            lines.append("")

        elif style == "reST":
            for r in raises:
                lines.append(f":raises {r}: description")
            lines.append("")

    return "\n".join(lines)
