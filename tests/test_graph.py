from app.graph import rag_graph


response = rag_graph.invoke(
    {
        "question": "What is Agentic AI?"
    }
)

print("=" * 80)

print("ANSWER\n")

print(response["answer"])

print("\n")

print("Retrieved Chunks:")

for chunk in response["retrieved_chunks"]:

    print("-" * 50)

    print(chunk[:250])

print("\nScores")

print(response["scores"])

print("=" * 80)