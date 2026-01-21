import streamlit as st
from research_graph import research_graph

st.set_page_config(page_title="Research Analyst", layout="wide")

st.title("Research Analyst")
#st.caption("Multi-agent research with memory & verification")

question = st.text_input(
    "Enter your research question:",
    placeholder="Impact of AI on Indian banking sector"
)

if st.button("Run Research") and question:
    with st.spinner("Researching..."):
        result = research_graph.invoke({
            "question": question
        })

    st.subheader("Final Research Report")
    st.markdown(result["final_report"])
