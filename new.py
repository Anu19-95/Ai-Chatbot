def get_health_advice(symptom):
    advice = {
        "headache": "Drink water and rest. If pain persists, consult a doctor.",
        "fever": "Monitor temperature, stay hydrated, and seek medical attention if severe.",
        "cough": "Try warm fluids and rest. See a doctor if it persists."
    }
    return advice.get(symptom.lower(), "Sorry, I don't have advice for that symptom.")