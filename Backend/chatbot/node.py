from typing import TypedDict

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_ollama import ChatOllama
from langgraph.graph import END, START, StateGraph

from PdfAI.Vector_Store import search

load_dotenv()

CHAT_MODEL = "gemini-1.5-flash"
llm = ChatGoogleGenerativeAI(model=CHAT_MODEL)
# llm = ChatOllama(model="llama2:7b-chat")


class AgentState(TypedDict):
    document: list
    question: str
    answer: str
    is_relevant: bool


def process(state: AgentState) -> AgentState:
    response = llm.invoke(state["messages"])
    return {
        "document": state["document"],
        "question": state["question"],
        "answer": response.content,
        "is_relevant": True,
    }


graph = StateGraph(AgentState)
graph.add_node("process", process)
graph.add_edge(START, "process")
graph.add_edge("process", END)
graph = graph.compile()


def retrieve_node(state: AgentState) -> AgentState:
    results = search(state["question"])
    return {"document": results}


def grade_node(state: AgentState) -> AgentState:
    if state["document"]:
        return {"is_relevant": True}
    return {"is_relevant": False}


def generate_node(state: AgentState) -> AgentState:
    question = state["question"]
    documents = state["document"]
    docs_text = "\n".join([doc.page_content for doc in documents])
    prompt = f"""Use the context below to answer the question: {question}
    if the question is not related to the context, say "I don't know"
    if the question is related to the context, answer the question
    context: {docs_text}
    question: {question}
    answer:
    """
    answer = llm.invoke(prompt)

    # Newer versions of langchain-google-genai return content as a list of
    # content-part dicts ({type, text, extras}) instead of a plain string.
    # Always coerce to a plain string before storing in state.
    content = answer.content
    if isinstance(content, list):
        content = "".join(
            part.get("text", "") if isinstance(part, dict) else str(part)
            for part in content
        )
    elif not isinstance(content, str):
        content = str(content)

    return {"answer": content}
