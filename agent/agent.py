async def process_request(text: str):

    # simple AI response (later we connect to LLM)
    if "appointment" in text.lower():
        return "Sure. What date would you like to book the appointment?"

    if "hello" in text.lower():
        return "Hello! How can I assist you today?"

    return "I can help you book appointments. Please tell me what you need."