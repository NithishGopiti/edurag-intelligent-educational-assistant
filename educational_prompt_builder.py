def build_prompt(student_context, retrieved_documents):

    return f'''
Educational Context:
{student_context}

Retrieved Learning Content:
{retrieved_documents}

Generate academic guidance.
'''
