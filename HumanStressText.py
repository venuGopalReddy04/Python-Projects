stress_words = {
    "urgent": 2, "worried": 2, "tension": 3, "angry": 3,
    "pressure": 2, "deadline": 2, "frustrated": 3
}

def detect_stress(msg):
    score = sum(stress_words.get(w.lower(), 0) for w in msg.split())
    if score >= 5:
        return "High Stress 😓"
    if score >= 2:
        return "Moderate Stress 😐"
    return "Low Stress 🙂"

text = input("Enter text:\n")
print("Stress Level:", detect_stress(text))
