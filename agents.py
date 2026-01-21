from langchain_google_genai import ChatGoogleGenerativeAI
from tools import web_search

llm = ChatGoogleGenerativeAI(
    model="models/gemini-2.5-flash",
    temperature=0
)


def planner_agent(question: str):
    prompt = f"""
    Break the research question into 3-5 clear sub-questions.
    Question: {question}
    Return as bullet points.
    """
    response = llm.invoke(prompt)
    return [
        line.strip("- ").strip()
        for line in response.content.split("\n")
        if line.strip()
    ]


def researcher_agent(sub_question: str):
    query = (
        f"{sub_question} "
        "Phidata agentic AI framework "
        "site:docs.phidata.com OR site:analyticsvidhya.com OR site:medium.com"
    )

    results = web_search(query)

    return results



def verifier_agent(results: list):
    return [r for r in results if r.get("source") and r.get("body")]


def writer_agent(question, verified_notes):
    notes_text = "\n\n".join(
        f"Source: {n.get('source')}\n{n.get('body')}"
        for n in verified_notes
    )

    prompt = f"""
You are a senior AI research analyst.

Answer the question below clearly and directly.

Use the research notes first.
If the notes are incomplete, use your general technical knowledge,
but DO NOT invent citations.
Only cite sources that appear in the notes.

Question:
{question}

Research Notes:
{notes_text}

Instructions:
- Do NOT say the entity is hypothetical
- Do NOT explain what a report would contain
- Give a direct, factual answer
- Be concise but complete
"""

    return llm.invoke(prompt).content
