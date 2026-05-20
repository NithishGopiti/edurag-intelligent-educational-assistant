assignment_guidance = {
    "Algorithms": "Break the problem into modular logical steps.",
    "Machine Learning": "Understand data preprocessing and feature selection."
}

def generate_assignment_guidance(topic):

    return assignment_guidance.get(
        topic,
        "Review topic fundamentals carefully."
    )
