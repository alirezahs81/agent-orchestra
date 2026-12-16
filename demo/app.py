import asyncio

import streamlit as st

from agent_orchestra.orchestrator import Orchestrator

st.set_page_config(
    page_title="Agent Orchestra",
    page_icon="🎭",
    layout="wide",
)

st.title("Agent Orchestra")
st.caption("Planner → Researcher → Critic → Executor → Summarizer")

with st.sidebar:
    st.header("About")
    st.markdown(
        """
This demo runs a five-agent pipeline:

1. **Planner** — step-by-step plan  
2. **Researcher** — gathers info (can use tools / web search)  
3. **Critic** — reviews and improves  
4. **Executor** — final answer  
5. **Summarizer** — executive summary  

If no `OPENAI_API_KEY` is set, a deterministic Mock LLM is used.
        """
    )
    use_judge = st.checkbox("Use LLM-as-judge evaluation", value=False)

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
            result = asyncio.run(
                orch.run(goal.strip(), evaluate=True, use_llm_judge=use_judge)
            )

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Plan")
            st.markdown(result["plan"])

            st.subheader("Research")
            st.markdown(result["research"])

            st.subheader("Critique")
            st.markdown(result["critique"])

        with col2:
            st.subheader("Final Answer")
            st.success(result["final"])

            if result.get("summary"):
                st.subheader("Summary")
                st.info(result["summary"])

            if result.get("evaluation"):
                ev = result["evaluation"]
                st.subheader("Evaluation")
                st.metric("Score", ev["score"])
                st.caption(f"Method: {ev.get('method', 'heuristic')}")
                for note in ev.get("notes", []):
                    st.write(f"- {note}")
