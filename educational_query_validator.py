def validate_query(payload):

    required_fields = [
        "subject_name",
        "topic_name",
        "question"
    ]

    for field in required_fields:

        if field not in payload:
            return False

    return True
