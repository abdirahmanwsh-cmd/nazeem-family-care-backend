SYMPTOM_MAP = {
    "fever": {
        "advice": "Stay hydrated, rest, and take paracetamol if needed. If fever exceeds 39°C or lasts more than 3 days, see a doctor.",
        "urgency": "moderate",
    },
    "headache": {
        "advice": "Rest in a quiet dark room, stay hydrated, and take a mild painkiller. If severe or sudden, seek medical attention.",
        "urgency": "low",
    },
    "cough": {
        "advice": "Drink warm fluids, use honey and lemon. If cough persists over 2 weeks or you have difficulty breathing, see a doctor.",
        "urgency": "low",
    },
    "chest pain": {
        "advice": "Chest pain can be serious. Stop any activity, sit down, and seek emergency care immediately.",
        "urgency": "high",
    },
    "shortness of breath": {
        "advice": "Sit upright and try to stay calm. If it doesn't improve in minutes, call emergency services immediately.",
        "urgency": "high",
    },
    "stomach pain": {
        "advice": "Avoid solid food for a few hours, drink clear fluids. If pain is severe or persistent, consult a doctor.",
        "urgency": "moderate",
    },
    "diarrhea": {
        "advice": "Stay hydrated with water and electrolytes. Avoid dairy and fatty foods. See a doctor if it lasts more than 2 days.",
        "urgency": "low",
    },
    "vomiting": {
        "advice": "Sip small amounts of water frequently. Avoid solid food until vomiting stops. Seek help if it persists.",
        "urgency": "moderate",
    },
    "sore throat": {
        "advice": "Gargle with warm salt water, drink warm fluids, and rest your voice. See a doctor if it lasts more than a week.",
        "urgency": "low",
    },
    "rash": {
        "advice": "Avoid scratching. Note if the rash spreads or is accompanied by fever — if so, see a doctor promptly.",
        "urgency": "moderate",
    },
    "dizziness": {
        "advice": "Sit or lie down immediately. Stay hydrated. If dizziness is frequent or severe, consult a doctor.",
        "urgency": "moderate",
    },
    "back pain": {
        "advice": "Rest, apply a warm compress, and take a mild painkiller. If pain radiates to legs or is severe, see a doctor.",
        "urgency": "low",
    },
    "fatigue": {
        "advice": "Ensure you are getting enough sleep, eating well, and staying hydrated. Persistent fatigue should be evaluated by a doctor.",
        "urgency": "low",
    },
    "high blood pressure": {
        "advice": "Reduce salt intake, avoid stress, and take prescribed medication. Monitor regularly and consult your doctor.",
        "urgency": "moderate",
    },
    "diabetes": {
        "advice": "Monitor blood sugar levels, follow your diet plan, and take prescribed medication. Regular checkups are essential.",
        "urgency": "moderate",
    },
}

DEFAULT_RESPONSE = {
    "reply": "I'm not sure about that specific symptom. Please book an appointment or request a call with one of our doctors for proper advice.",
    "urgency": "unknown",
}


def get_symptom_response(message: str) -> dict:
    message_lower = message.lower()
    for symptom, data in SYMPTOM_MAP.items():
        if symptom in message_lower:
            return {
                "reply": data["advice"],
                "urgency": data["urgency"],
                "matched_symptom": symptom,
            }
    return DEFAULT_RESPONSE
