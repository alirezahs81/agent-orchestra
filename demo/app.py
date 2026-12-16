import asyncio

import streamlit as st

from agent_orchestra.orchestrator import Orchestrator

st.set_page_config(page_title="Agent Orchestra", page_icon="orchestra", layout="wide")

st.title("Agent Orchestra")
st.caption("Multi-agent LLM system — Planner → Researcher → Critic → Executor")

goal = st.text_area(
    "Enter your goal",
    value="What are the main advantages and trade-offs of multi-agent LLM systems?",
    height=100,
)

if st.button("Run Agents", type="primary"):
    with st.spinner("Agents are working..."):
        orch = Orchestrator()
        result = asyncio.run(orch.run(goal))

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Plan")
        st.markdown(result["plan"])

        st.subheader("Research")
        st.markdown(result["research"])

    with col2:
        st.subheader("Critique")
        st.markdown(result["critique"])

        st.subheader("Final Answer")
        st.success(result["final"])
