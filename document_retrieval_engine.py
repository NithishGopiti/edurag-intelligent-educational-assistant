knowledge_documents = [
    "Algorithms improve computational efficiency.",
    "Machine learning models learn patterns from data.",
    "Calculus supports optimization and modeling."
]

def retrieve_documents(query):

    results = []

    for document in knowledge_documents:

        if query.lower()[0] in document.lower():
            results.append(document)

    return results
