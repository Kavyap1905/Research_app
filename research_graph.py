from langgraph.graph import StateGraph
from typing import TypedDict, List
from agents import planner_agent, researcher_agent, verifier_agent, writer_agent


class ResearchState(TypedDict):
    question: str
    sub_questions: List[str]
    research_notes: List
    verified_notes: List
    final_report: str


graph = StateGraph(ResearchState)

graph.add_node("plan", lambda s: {
    "sub_questions": planner_agent(s["question"])
})

graph.add_node("research", lambda s: {
    "research_notes": sum(
        [researcher_agent(q) for q in s["sub_questions"]],
        []
    )
})

graph.add_node("verify", lambda s: {
    "verified_notes": verifier_agent(s["research_notes"])
})

graph.add_node("write", lambda s: {
    "final_report": writer_agent(
        s["question"],
        s["verified_notes"]
    )
})

graph.set_entry_point("plan")
graph.add_edge("plan", "research")
graph.add_edge("research", "verify")
graph.add_edge("verify", "write")


research_graph = graph.compile()
