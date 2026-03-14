def score_prompt(prompt):

    score = 0

    if len(prompt.split()) > 5:
        score += 50

    if "lighting" in prompt.lower():
        score += 25

    if "cinematic" in prompt.lower():
        score += 25

    return score