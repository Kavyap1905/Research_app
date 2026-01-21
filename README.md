Created a streamlit app called Research Analyst using Agentic AI approach.
App link - https://researchapp-graph.streamlit.app/

Technology used:
1. Langchain
2. LangGraph
3. Duckduckgo-search
4. Google Gemini

Used langgrpah to guide the agents in a right flow.
I created a planner agent that breaks the user’s question into 3–5 focused sub-questions. This helps improve research depth and coverage.
These sub-questions are passed to a research agent, which performs web search using DuckDuckGo Search and collects results along with their source links.
The results are then passed to a verifier agent, which filters out low-quality data by keeping only entries that contain both meaningful content and valid source links.
Finally, the writer agent uses the verified research notes and a strict prompt to generate a clear, factual final report without hallucinating sources.
