import os
from openai import OpenAI
from prompts import PROMPTS
from utils import safe_parse_json, log_route

# Load client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

INTENTS = ["code", "data", "writing", "career", "unclear"]

def classify_intent(message: str):
    classifier_prompt = f"""
Classify the user's intent. Choose one label from: {', '.join(INTENTS)}.
Respond ONLY with JSON: {{ "intent": "label", "confidence": float }}.
User message: "{message}"
"""
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are an intent classifier."},
            {"role": "user", "content": classifier_prompt}
        ],
        temperature=0
    )

    text = response.choices[0].message.content
    return safe_parse_json(text)

def route_and_respond(message: str, intent_data: dict):
    intent = intent_data.get("intent", "unclear")
    confidence = intent_data.get("confidence", 0.0)

    final_prompt = PROMPTS.get(intent, PROMPTS["unclear"]) if confidence >= 0.7 else PROMPTS["unclear"]

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": final_prompt},
            {"role": "user", "content": message}
        ],
        temperature=0.7
    )

    final_text = response.choices[0].message.content
    log_route(intent, confidence, message, final_text)
    return final_text

if __name__ == "__main__":
    print("LLM Prompt Router CLI started. Type your messages below:")
    while True:
        try:
            msg = input("User: ")
            if not msg.strip():
                continue
            intent_data = classify_intent(msg)
            answer = route_and_respond(msg, intent_data)
            print("AI:", answer)
        except KeyboardInterrupt:
            print("\nExiting CLI. Goodbye! ")
            break
        except Exception as e:
            print("Error:", e)