memory_store = {}

def save_learning_context(student_id, interaction):

    if student_id not in memory_store:
        memory_store[student_id] = []

    memory_store[student_id].append(interaction)

def retrieve_learning_context(student_id):

    return memory_store.get(student_id, [])
