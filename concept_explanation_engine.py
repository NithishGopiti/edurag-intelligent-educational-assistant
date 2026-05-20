concept_store = {
    "Algorithms": "Algorithms define step-by-step problem-solving workflows.",
    "Calculus": "Calculus studies continuous mathematical change.",
    "Machine Learning": "Machine learning enables systems to learn from data."
}

def explain_concept(topic):

    return concept_store.get(
        topic,
        "General academic explanation."
    )
