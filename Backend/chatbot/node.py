from dotenv import load_dotenv
from langgraph.graph import StateGraph, END, START
from langchain_ollama import ChatOllama
from typing import TypedDict
from PdfAI.Vector_Store import search

load_dotenv()

class AgentState(TypedDict):
    document: list
    question: str
    answer: str
    is_relevant: bool

llm = ChatOllama(model="llama2:7b-chat")

def process(state: AgentState) -> AgentState:
    response = llm.invoke(state["messages"])
    return {"document": state["document"], "question": state["question"], "answer": response.content, "is_relevant": True}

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
    else:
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
    return {"answer": answer.content}