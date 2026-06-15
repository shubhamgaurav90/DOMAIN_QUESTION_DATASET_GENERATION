def validate_question(question):
    
    if not question:
        return False, "Question cannot be empty"

    if len(question.strip()) < 10:
        return False, "Question is too short"

    if not question.endswith("?"):
        return False, "Question must end with ?"

    return True, "Valid Question"