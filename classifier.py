def classify_question(text: str) -> str:
    text = text.lower()

    eligibility_keywords = [
        "work authorization",
        "eligible",
        "right to work",
        "visa",
        "sponsorship",
        "criminal",
        "conviction"
    ]

    subjective_keywords = [
        "why",
        "describe",
        "explain",
        "motivation",
        "experience",
        "cover letter",
        "tell us"
    ]

    for k in eligibility_keywords:
        if k in text:
            return "eligibility"

    for k in subjective_keywords:
        if k in text:
            return "subjective"

    return "factual"
