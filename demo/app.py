import asyncio

import streamlit as st

from agent_orchestra.orchestrator import Orchestrator

st.set_page_config(
    page_title="Agent Orchestra",
    page_icon="🎭",
    layout="wide",
)

st.title("Agent Orchestra")
st.caption("Multi-agent LLM system — Planner → Researcher → Critic → Executor")

with st.sidebar:
    st.header("About")
    st.markdown(
        """
This demo runs a fixed four-agent pipeline:

1. **Planner** — creates a step-by-step plan  
2. **Researcher** — gathers relevant information  
3. **Critic** — reviews and suggests improvements  
4. **Executor** — produces the final answer  

If no `OPENAI_API_KEY` is set, a deterministic Mock LLM is used.
        """
    )

goal = st.text_area(
    "Enter your goal",
    value="What are the main advantages and trade-offs of multi-agent LLM systems?",
    height=120,
)

if st.button("Run Agents", type="primary", use_container_width=True):
    if len(goal.strip()) < 3:
        st.warning("Please enter a longer goal.")
    else:
        with st.spinner("Agents are working..."):
            orch = Orchestrator()
            result = asyncio.run(orch.run(goal.strip()))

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
