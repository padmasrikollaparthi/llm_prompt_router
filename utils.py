# utils.py
import json

def safe_parse_json(response_text):
    """Parse LLM JSON safely; return default unclear if parsing fails."""
    try:
        data = json.loads(response_text)
        if "intent" in data and "confidence" in data:
            return data
        else:
            raise ValueError("Invalid keys")
    except Exception:
        return {"intent": "unclear", "confidence": 0.0}

def log_route(intent, confidence, user_message, final_response, log_file="route_log.jsonl"):
    """Append a JSON line to the log file."""
    import json
    entry = {
        "intent": intent,
        "confidence": confidence,
        "user_message": user_message,
        "final_response": final_response
    }
    with open(log_file, "a") as f:
        f.write(json.dumps(entry) + "\n")