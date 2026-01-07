import streamlit as st
import tempfile

from parser import parse_file
from extractor import extract_definitions, get_function_metadata
from docstring_generator import generate_baseline_docstring
from coverage import generate_coverage_report

st.set_page_config(page_title="Automated Docstring Generator")

st.title("🧠 Automated Python Docstring Generator")
st.write("Upload a Python file to generate baseline docstrings and coverage report.")

uploaded_file = st.file_uploader("Upload Python file", type=["py"])

if uploaded_file:
    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as tmp:
        tmp.write(uploaded_file.read())
        file_path = tmp.name

    # Parse & extract
    tree = parse_file(file_path)
    functions, classes = extract_definitions(tree)

    metadata_list = []

    st.subheader("📌 Generated Docstrings")

    for func in functions:
        meta = get_function_metadata(func)
        metadata_list.append(meta)

        if not meta["has_docstring"]:
            st.code(generate_baseline_docstring(meta), language="python")

    # Coverage report
    report = generate_coverage_report(metadata_list)

    st.subheader("📊 Docstring Coverage Report")
    st.json(report)
