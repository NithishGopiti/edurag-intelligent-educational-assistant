from faker import Faker
import random
import json

fake = Faker()

SUBJECTS = [
    "Mathematics",
    "Physics",
    "Computer Science",
    "Biology"
]

TOPICS = [
    "Algorithms",
    "Calculus",
    "Data Structures",
    "Machine Learning"
]

def generate_student_query():

    return {
        "subject_name": random.choice(SUBJECTS),
        "topic_name": random.choice(TOPICS),
        "question": fake.sentence(nb_words=14)
    }

if __name__ == "__main__":

    for _ in range(5):
        print(
            json.dumps(
                generate_student_query()
            )
        )
