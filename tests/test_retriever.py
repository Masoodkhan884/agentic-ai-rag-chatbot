from app.retriever import Retriever

retriever = Retriever(k=4)

query = "What are autonomous agents?"

results = retriever.retrieve(query)

print("=" * 80)

for i, (doc, score) in enumerate(results, start=1):

    print(f"\nResult {i}")
    print("-" * 80)

    print(f"Similarity Score: {score}")

    print("Metadata:")
    print(doc.metadata)

    print("\nContent:")
    print(doc.page_content[:500])

print("=" * 80)