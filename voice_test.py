import speech_recognition as sr
import pyttsx3
import time
import ollama


engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()



conversation_memory = []

def add_memory(user, assistant):
    conversation_memory.append({
        "user": user,
        "assistant": assistant
    })

def get_context():
    context = ""
    for item in conversation_memory[-5:]:
        context += f"User: {item['user']}\nAssistant: {item['assistant']}\n"
    return context



appointments = {}

def book_appointment(name, date):
    appointments[name] = date
    return f"Appointment booked for {name} on {date}"

def reschedule_appointment(name, new_date):
    if name in appointments:
        appointments[name] = new_date
        return f"Appointment rescheduled to {new_date}"
    return "No appointment found"

def cancel_appointment(name):
    if name in appointments:
        del appointments[name]
        return "Appointment cancelled"
    return "No appointment found"



def handle_tools(text):

    text = text.lower()

    if "book" in text:
        return book_appointment("patient", "tomorrow")

    if "reschedule" in text:
        return reschedule_appointment("patient", "next monday")

    if "cancel" in text:
        return cancel_appointment("patient")

    return None


def get_ai_response(text):

    tool_response = handle_tools(text)

    if tool_response:
        return tool_response

    context = get_context()

    prompt = f"""
You are a multilingual healthcare appointment assistant.

Conversation history:
{context}

User request:
{text}
"""

    try:
        response = ollama.chat(
            model="phi3",
            messages=[{"role": "user", "content": prompt}]
        )

        return response["message"]["content"]

    except Exception as e:
        print("Local AI Error:", e)
        return "Sorry, I had trouble understanding that."


recognizer = sr.Recognizer()

def listen():

    with sr.Microphone() as source:
        print("🎤 Speak now...")

        audio = recognizer.listen(source)

        try:
            text = recognizer.recognize_google(audio)
            print("User:", text)
            return text

        except:
            print("Sorry I didn't understand.")
            return None



while True:

    text = listen()

    if not text:
        continue

    start_time = time.time()

    reply = get_ai_response(text)

    latency = (time.time() - start_time) * 1000

    print(f"Latency: {latency:.2f} ms")

    speak(reply)

    add_memory(text, reply)