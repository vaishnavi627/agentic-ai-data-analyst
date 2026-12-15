def show_metric(label: str, value):
    """Small reusable UI helper; import into the Streamlit app when needed."""
    import streamlit as st
    st.metric(label, value)
