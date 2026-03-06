def apply_guardrails(answer):

    banned = ["hack","illegal"]

    for word in banned:
        if word in answer.lower():
            return "Response blocked due to safety policy."

    return answer