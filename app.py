import streamlit as st
import tempfile
import os
import ast

from docugenius.core import (
    parse_file,
    extract_definitions,
    get_function_metadata,
    generate_coverage_report,
    instrument_tree,
    generate_instrumented_code,
    validate_file,
)

# -------------------------------------------------
# UI SETUP
# -------------------------------------------------
st.set_page_config(page_title="Automated Docstring Generator", layout="wide")
st.title("🧠 Automated Docstring Generator")

st.markdown(
    "Upload a Python file to analyze documentation coverage and generate PEP-257 compliant docstrings."
)

# ---------------- SIDEBAR CONFIG ----------------
with st.sidebar:
    st.header("⚙️ Configuration")

    style = st.selectbox(
        "Docstring Style",
        ["google", "numpy", "reST"],
    )

    filter_option = st.selectbox(
        "Function Filter",
        ["All", "Documented Only", "Undocumented Only"],
    )

    search_query = st.text_input("🔍 Search Function Name")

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

    tree = parse_file(file_path)
    functions, classes = extract_definitions(tree)

    before_metadata = [get_function_metadata(func) for func in functions]

    # Apply Filter
    metadata = before_metadata
    if filter_option == "Documented Only":
        metadata = [m for m in metadata if m["has_docstring"]]
    elif filter_option == "Undocumented Only":
        metadata = [m for m in metadata if not m["has_docstring"]]

    # Apply Search
    if search_query:
        metadata = [
            m for m in metadata if search_query.lower() in m["name"].lower()
        ]

    # =================================================
    # BEFORE REPORT
    # =================================================
    before_coverage = generate_coverage_report(before_metadata)
    before_violations = validate_file(original_source)

    total_before = before_coverage["total_functions"]
    compliance_before = round(
        ((total_before - len(before_violations)) / total_before) * 100, 2
    ) if total_before > 0 else 0

    st.subheader("📊 Before Docstring Generation")

    b1, b2, b3 = st.columns(3)
    b1.metric("Total Functions", before_coverage["total_functions"])
    b2.metric("Documented", before_coverage["documented_functions"])
    b3.metric("Undocumented", before_coverage["undocumented_functions"])

    st.write(f"Coverage: {before_coverage['coverage_percent']}%")
    st.write(f"Compliance: {compliance_before}%")

    # =================================================
    # DOCSTRING GENERATION
    # =================================================
    instrumented_tree = instrument_tree(tree, before_metadata, style)
    instrumented_code = generate_instrumented_code(instrumented_tree)

    # =================================================
    # AFTER REPORT
    # =================================================
    new_tree = ast.parse(instrumented_code)
    new_functions, _ = extract_definitions(new_tree)
    after_metadata = [get_function_metadata(func) for func in new_functions]

    after_coverage = generate_coverage_report(after_metadata)
    after_violations = validate_file(instrumented_code)

    total_after = after_coverage["total_functions"]
    compliance_after = round(
        ((total_after - len(after_violations)) / total_after) * 100, 2
    ) if total_after > 0 else 0

    st.subheader("📊 After Docstring Generation")

    a1, a2, a3 = st.columns(3)
    a1.metric("Total Functions", after_coverage["total_functions"])
    a2.metric("Documented", after_coverage["documented_functions"])
    a3.metric("Undocumented", after_coverage["undocumented_functions"])

    st.write(f"Coverage: {after_coverage['coverage_percent']}%")
    st.write(f"Compliance: {compliance_after}%")

    # ---------------- IMPROVEMENT INDICATOR ----------------
    improvement = compliance_after - compliance_before

    if improvement > 0:
        st.success(f"📈 Compliance Improved by {improvement}%")
    elif improvement < 0:
        st.error(f"📉 Compliance Reduced by {abs(improvement)}%")
    else:
        st.info("ℹ️ No change in compliance.")

    # =================================================
    # PEP-257 Violations (Expandable)
    # =================================================
    with st.expander("📌 PEP-257 Violations - After"):
        if after_violations:
            st.write(f"Total Violations: {len(after_violations)}")
            for v in after_violations:
                st.write(
                    f"- Line {v['line']} | {v['code']} | {v['message']}"
                )
        else:
            st.success("✅ No PEP-257 violations detected.")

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
        st.info("No raises or yields detected.")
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
    with st.expander("📄 Generated Code", expanded=True):
        st.code(instrumented_code, language="python")

    # ---------------- DOWNLOAD BUTTON ----------------
    st.download_button(
        label="⬇️ Download Generated File",
        data=instrumented_code,
        file_name="generated_docstrings.py",
        mime="text/plain",
    )

    os.unlink(file_path)
