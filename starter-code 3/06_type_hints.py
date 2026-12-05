def search_docs(query: str, max_results: int = 3) -> list[str]:
    """Search the internal knowledge base for relevant snippets."""
    # Simulated search results
    return [f"Result {i+1} for '{query}'" for i in range(max_results)]

hits = search_docs("refund policy", max_results=2)
print(hits)