def format_context(results):
    context = []

    for doc, score in results:
        context.append(doc.page_content)

    return "\n\n".join(context)