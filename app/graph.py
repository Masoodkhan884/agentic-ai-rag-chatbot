from langgraph.graph import StateGraph, START, END

from app.state import GraphState
from app.llm import llm
from app.prompts import SYSTEM_PROMPT
from app.logger import logger
from app.retriever import retrieve_documents


def retrieve_node(state: GraphState):

    question = state["question"]

    logger.info(f"Retrieving documents for: {question}")

    results = retrieve_documents(question)

    chunks = []
    scores = []
    metadata = []

    for doc, score in results:
        chunks.append(doc.page_content[:250])  # Return only preview
        scores.append(float(score))
        metadata.append(doc.metadata)

    context = "\n\n".join([doc.page_content for doc, score in results])

    logger.info(f"Retrieved {len(results)} chunks.")

    return {
        "context": context,
        "retrieved_chunks": chunks,
        "scores": scores,
        "metadata": metadata,
    }


def generate_node(state: GraphState):

    logger.info("Generating answer...")

    prompt = SYSTEM_PROMPT.format(
        context=state["context"],
        question=state["question"]
    )

    response = llm.invoke(prompt)

    logger.info("Answer generated successfully.")

    return {
        "answer": response.content
    }


graph = StateGraph(GraphState)

graph.add_node("retrieve", retrieve_node)
graph.add_node("generate", generate_node)

graph.add_edge(START, "retrieve")
graph.add_edge("retrieve", "generate")
graph.add_edge("generate", END)

rag_graph = graph.compile()