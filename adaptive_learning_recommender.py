learning_paths = {
    "Beginner": "Focus on conceptual fundamentals and examples.",
    "Intermediate": "Practice structured problem-solving exercises.",
    "Advanced": "Implement real-world projects and optimizations."
}

def recommend_learning_path(level):

    return learning_paths.get(
        level,
        "General academic learning path."
    )
