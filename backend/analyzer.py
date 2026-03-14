def analyze_prompt(prompt):

    issues = []

    if len(prompt.split()) < 5:
        issues.append("Prompt is too short")

    if "lighting" not in prompt.lower():
        issues.append("Lighting missing")

    if "cinematic" not in prompt.lower():
        issues.append("Style missing")

    return issues