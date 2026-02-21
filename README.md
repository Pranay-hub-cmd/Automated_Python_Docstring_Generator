# 📘 DocGenPranay  
### Automated Python Docstring Generator

---

## 🚀 Overview

DocGenPranay is a Python-based automated docstring generation tool that inserts **PEP-257 compliant docstrings** into Python source files using Abstract Syntax Tree (AST) analysis.

It supports:

- 🖥 Command-Line Interface (CLI)
- 🌐 Streamlit Web Interface
- 📊 Documentation Coverage Analysis
- ✅ PEP-257 Compliance Validation
- ⚠ Automatic Raises & Yields Detection
- 📥 Downloadable Generated Files

---

## ✨ Features

- Automatic docstring generation
- Google / NumPy / reST style support
- Before & After compliance comparison
- Minimum coverage enforcement
- Minimum compliance enforcement
- Multiple file processing
- Edge case test coverage using pytest

---

# 📦 Installation

## 🔹 Development Mode

```bash
python3 -m pip install -e .
```

---

## 🔹 Production Build

```bash
rm -rf dist build *.egg-info
python3 -m build
python3 -m pip install dist/docgenpranay-0.1.0-py3-none-any.whl
```

---

## 🔹 Verify Installation

```bash
docgenpranay --help
```

---

# 🖥 CLI Usage

## 🔹 Basic Usage

```bash
docgenpranay demo.py
```

---

## 🔹 Multiple Files

```bash
docgenpranay file1.py file2.py
```

---

## 🔹 Choose Docstring Style

```bash
docgenpranay demo.py --style numpy
```

Available styles:

- `google`
- `numpy`
- `reST`

---

## 🔹 Enforce Documentation Quality

```bash
docgenpranay demo.py --min-coverage 90 --min-compliance 85
```

If thresholds are not met, the CLI exits with a non-zero status code.

---

# 🌐 Web Interface (Streamlit)

Run:

```bash
streamlit run app.py
```

## Web Features

- Before & After Coverage Report
- Compliance Improvement Indicator
- PEP-257 Violations Display
- Function Search & Filtering
- Raises & Yields Detection
- Download Generated File

---

# 🧪 Testing

Run the test suite:

```bash
python3 -m pytest -q
```

## Edge Cases Covered

- Empty files
- Nested functions
- Classes without methods
- Existing docstrings preservation
- Syntax errors
- Compliance validation

---

# 🏗 Architecture

```
docugenius/
│
├── core.py        # AST parsing, docstring generation, validation
├── cli.py         # Command-line interface
│
tests/
│   └── test_edge_cases.py
│
app.py             # Streamlit UI
pyproject.toml     # Packaging configuration
README.md          # Project documentation
```

---

# 🔄 Example Workflow

## Scenario: Improving Project Documentation

1. Run CLI:

```bash
docgenpranay my_project.py --min-coverage 95
```

2. Review output coverage and compliance  
3. Use Streamlit UI for visual analysis  
4. Download generated file  
5. Re-run validation  

---

# ⚙ Configuration Options

| Option | Description |
|--------|------------|
| `--style` | Choose docstring format |
| `--min-coverage` | Enforce minimum documentation coverage |
| `--min-compliance` | Enforce minimum PEP-257 compliance |

---

# 🤝 Contribution Guidelines

1. Fork repository  
2. Create feature branch  
3. Write tests  
4. Ensure all tests pass:

```bash
python3 -m pytest
```

5. Submit pull request  

---

# ⚠ Limitations

- Parameter descriptions are placeholders
- No type inference support
- Strict PEP-257 formatting rules may show minor warnings

---

# 🔮 Future Improvements

- AI-generated docstring descriptions
- Automatic type inference
- JSON report export
- GitHub Actions CI pipeline
- Public PyPI release

---

# 📜 License

Academic project for educational use.

---

# 👨‍💻 Author

Muddam Pranay