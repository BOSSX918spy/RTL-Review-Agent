import streamlit as st

from lint_runner import run_lint
from lint_parser import parse_lint
from ai_agent import explain_findings
from autofix_agent import fix_rtl

st.set_page_config(
    page_title="RTL Review Agent",
    layout="wide"
)

st.title("RTL Review Agent")
st.caption("Built by Gurnoor Singh")

# --------------------------------
# RTL INPUT
# --------------------------------

default_code = st.session_state.get("rtl", "")

code = st.text_area(
    "Paste SystemVerilog RTL",
    value=default_code,
    height=400
)

# --------------------------------
# ANALYZE RTL
# --------------------------------

if st.button("Analyze RTL"):

    if not code.strip():
        st.warning("Please paste RTL.")
        st.stop()

    lint_output = run_lint(code)

    findings = parse_lint(lint_output)

    st.session_state["rtl"] = code
    st.session_state["lint_output"] = lint_output
    st.session_state["findings"] = findings

    if "analysis" in st.session_state:
        del st.session_state["analysis"]

    if "fixed_rtl" in st.session_state:
        del st.session_state["fixed_rtl"]

# --------------------------------
# SHOW RAW VERILATOR OUTPUT
# --------------------------------

if "lint_output" in st.session_state:

    st.header("Raw Verilator Output")

    st.code(
        st.session_state["lint_output"]
    )

# --------------------------------
# SHOW FINDINGS
# --------------------------------

if "findings" in st.session_state:

    findings = st.session_state["findings"]

    st.header("Lint Findings")

    if not findings:

        st.success("No lint issues found.")

    else:

        for finding in findings:

            raw = finding.get("raw", "")

            if finding["type"] == "error":

                st.error(raw)

            else:

                st.warning(raw)

# --------------------------------
# EXPLAIN FINDINGS
# --------------------------------

if "findings" in st.session_state:

    findings = st.session_state["findings"]

    if findings:

        if st.button("Explain Findings"):

            with st.spinner("Running Qwen..."):

                analysis = explain_findings(
                   
                    findings
                )

            st.session_state["analysis"] = analysis

# --------------------------------
# SHOW ANALYSIS
# --------------------------------

if "analysis" in st.session_state:

    st.header("AI Analysis")

    st.markdown(
        st.session_state["analysis"]
    )

# --------------------------------
# AUTO FIX RTL
# --------------------------------

if "findings" in st.session_state:

    findings = st.session_state["findings"]

    if findings:

        if st.button("Auto Fix RTL"):

            with st.spinner("Generating fix..."):

                fixed_rtl = fix_rtl(
                    st.session_state["rtl"],
                    findings
                )

            st.session_state["fixed_rtl"] = fixed_rtl

# --------------------------------
# SHOW FIXED RTL
# --------------------------------

if "fixed_rtl" in st.session_state:

    st.header("Suggested Fixed RTL")

    st.code(
        st.session_state["fixed_rtl"],
        language="verilog"
    )

    try:

        relint = run_lint(
            st.session_state["fixed_rtl"]
        )

        st.header("Re-Lint Results")

        st.code(relint)

    except Exception as e:

        st.error(
            f"Re-lint failed: {e}"
        )
