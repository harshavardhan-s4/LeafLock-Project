import re

def check_strength(username, password):
    feedback = []
    score = 0

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password must be at least 8 characters long")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers")

    if re.search(r"[@#$%^&+=_]", password):
        score += 1
    else:
        feedback.append("Add special characters")

    if username in password:
        feedback.append("Password should not contain your username")

    strength = ["Very Weak", "Weak", "Moderate", "Strong", "Very Strong"]
    return {"strength": strength[min(score, 4)], "feedback": feedback}
