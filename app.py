import streamlit as st
import tempfile
import os
import ast

from ast_parser import parse_file
from extractor import extract_definitions, get_function_metadata
from coverage import generate_coverage_report
from instrumentor import instrument_tree, generate_instrumented_code
from validator import validate_file_with_pydocstyle, count_violations

# -------------------------------------------------
# UI SETUP
# -------------------------------------------------
st.set_page_config(page_title="Automated Docstring Generator")
st.title("🧠 Automated Docstring Generator")

style = st.selectbox("Docstring Style", ["google", "numpy", "reST"])
uploaded_file = st.file_uploader("Upload Python file", type=["py"])

# -------------------------------------------------
# MAIN FLOW
# -------------------------------------------------
if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as tmp:
        tmp.write(uploaded_file.read())
        file_path = tmp.name

    with open(file_path, "r") as f:
        original_source = f.read()

    # =================================================
    # BEFORE DOCSTRING GENERATION
    # =================================================
    tree = parse_file(file_path)
    functions, classes = extract_definitions(tree)

    before_metadata = [
        get_function_metadata(func) for func in functions
    ]

    before_coverage = generate_coverage_report(before_metadata)
    before_violations = validate_file_with_pydocstyle(original_source)

    # derive undocumented list manually (SAFE)
    before_undocumented_list = [
        m["name"] for m in before_metadata if not m["has_docstring"]
    ]

    total_before = len(functions)
    compliance_before = round(
        ((total_before - len(before_violations)) / total_before) * 100, 2
    ) if total_before > 0 else 0

    st.subheader("📊 Documentation Coverage & Compliance Report – Before")

    st.write(f"Total Functions: {total_before}")
    st.write(f"Documented Functions: {before_coverage['documented_functions']}")
    st.write(f"Undocumented Functions: {before_coverage['undocumented_functions']}")
    st.write(
        "Undocumented List: "
        + (", ".join(before_undocumented_list) if before_undocumented_list else "None")
    )
    st.write(f"Coverage Percentage: {before_coverage['coverage_percent']}%")
    st.write(f"Compliance Percentage: {compliance_before}%")

    st.subheader("📌 PEP-257 Violations – Before")
    st.write(f"Total Violations: {count_violations(before_violations)}")

    if before_violations:
        for v in before_violations:
            st.write(
                f"- Line {v['line']} | {v['code']} | {v['message']}"
            )
    else:
        st.success("✅ No PEP-257 violations before generation.")

    # =================================================
    # DOCSTRING GENERATION
    # =================================================
    instrumented_tree = instrument_tree(tree, before_metadata, style)
    instrumented_code = generate_instrumented_code(instrumented_tree)

    # =================================================
    # AFTER DOCSTRING GENERATION (RE-PARSE)
    # =================================================
    new_tree = ast.parse(instrumented_code)
    new_functions, _ = extract_definitions(new_tree)

    after_metadata = [
        get_function_metadata(func) for func in new_functions
    ]

    after_coverage = generate_coverage_report(after_metadata)
    after_violations = validate_file_with_pydocstyle(instrumented_code)

    after_undocumented_list = [
        m["name"] for m in after_metadata if not m["has_docstring"]
    ]

    total_after = len(new_functions)
    compliance_after = round(
        ((total_after - len(after_violations)) / total_after) * 100, 2
    ) if total_after > 0 else 0

    st.subheader("📊 Documentation Coverage & Compliance Report – After")

    st.write(f"Total Functions: {total_after}")
    st.write(f"Documented Functions: {after_coverage['documented_functions']}")
    st.write(f"Undocumented Functions: {after_coverage['undocumented_functions']}")
    st.write(
        "Undocumented List: "
        + (", ".join(after_undocumented_list) if after_undocumented_list else "None")
    )
    st.write(f"Coverage Percentage: {after_coverage['coverage_percent']}%")
    st.write(f"Compliance Percentage: {compliance_after}%")

    st.subheader("📌 PEP-257 Violations – After")
    st.write(f"Total Violations: {count_violations(after_violations)}")

    # =================================================
    # RAISES & YIELDS
    # =================================================
    st.subheader("⚠️ Raises & Yields")

    all_raises = set()
    generator_functions = []

    for meta in after_metadata:
        if meta["raises"]:
            all_raises.update(meta["raises"])
        if meta["is_generator"]:
            generator_functions.append(meta["name"])

    if not all_raises and not generator_functions:
        st.info("No raises or yields detected in this file.")
    else:
        if all_raises:
            st.markdown("**Raised Exceptions:**")
            for r in sorted(all_raises):
                st.write(f"- {r}")

        if generator_functions:
            st.markdown("**Generator Functions:**")
            for g in generator_functions:
                st.write(f"- {g}")

    # =================================================
    # GENERATED CODE
    # =================================================
    st.subheader("📄 Generated Code")
    st.code(instrumented_code, language="python")

    os.unlink(file_path)
