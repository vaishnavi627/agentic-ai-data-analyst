import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
import pandas as pd

from agents.llm_factory import get_chat_model
from graph.workflow import invoke_workflow
from services.dataset_service import load_dataset, profile_dataset
from visualization.chart_generator import make_chart

st.set_page_config(page_title="Agentic AI Data Analyst", page_icon="📊", layout="wide")
st.title("📊 Agentic AI Data Analyst")
st.caption("Upload a dataset, ask a question, and let the analysis workflow select approved tools.")

uploaded = st.file_uploader("Upload CSV or Excel", type=["csv", "xlsx", "xls"])
question = st.text_area(
    "What would you like to analyze?",
    placeholder="Example: Which department has the highest attrition rate?",
)

if uploaded:
    try:
        df = load_dataset(uploaded.getvalue(), uploaded.name)
        st.session_state["dataset"] = df
        st.session_state["dataset_name"] = uploaded.name
        st.subheader("Dataset preview")
        st.dataframe(df.head(20), use_container_width=True)
        with st.expander("Dataset profile", expanded=True):
            st.json(profile_dataset(df))
    except Exception as exc:
        st.error(f"Could not load this file: {exc}")

if st.button("Run analysis", type="primary", disabled=("dataset" not in st.session_state or not question.strip())):
    try:
        model = get_chat_model()

        initial_state = {
            "dataset": st.session_state["dataset"],
            "dataset_metadata": profile_dataset(st.session_state["dataset"]),
            "user_question": question,
            "messages": [],
            "plan": {},
            "tool_results": [],
            "validation_status": "pending",
            "validation_feedback": "",
            "last_error": "",
            "retry_count": 0,
            "max_retries": 2,
            "final_report": "",
            "chart_spec": {},
        }
        with st.spinner("Agents are planning and analyzing your dataset..."):
            result = invoke_workflow(model, initial_state)
        if result.get("last_error") and not result.get("tool_results"):
            st.error(result["last_error"])
        else:
            st.success("Workflow finished")
            st.subheader("Analysis report")
            st.markdown(result.get("final_report") or "No report was generated.")
            if result.get("tool_results"):
                st.subheader("Validated results")
                for item in result["tool_results"]:
                    st.write(item)
            chart = make_chart(result.get("tool_results", []), result.get("chart_spec", {}))
            if chart is not None:
                st.plotly_chart(chart, use_container_width=True)
            with st.expander("Workflow details"):
                st.write("Plan", result.get("plan"))
                st.write("Validation", result.get("validation_status"))
                st.write("Retries", result.get("retry_count"))
    except Exception as exc:
        st.exception(exc)
        st.info("Check your .env file, API key, model availability and installed dependencies.")
