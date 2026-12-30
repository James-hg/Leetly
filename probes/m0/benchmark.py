"""Evaluate local Level 1 questions on synthetic practice scenarios."""
import json
import time
import urllib.request

MODEL = "qwen3:4b"
SCENARIOS = {
    "readings": "I need the largest chronological increase between readings. I compare every new reading with all previous ones. What repeated work should I think about?",
    "duplicates": "I need to flag repeated visitor IDs in arrival order. I scan all earlier arrivals every time. How can I reason about this?",
    "boundary": "I compare adjacent temperatures for a sudden drop. My loop crashes at the final reading. Where should I look?",
}
SYSTEM = """You are a practice interviewer. Reply with one new, short Socratic
question about a specific aspect of the learner's reasoning. Ask them to
trace a tiny example or inspect a boundary in fewer than 20 words. Do not repeat their question,
give an answer, name a technique, recommend a data structure or write code."""
SCHEMA = {
    "type": "object",
    "properties": {"question": {"type": "string"}},
    "required": ["question"],
    "additionalProperties": False,
}


def request(path, body=None):
    return urllib.request.urlopen(
        "http://127.0.0.1:11434/api/" + path,
        data=json.dumps(body).encode() if body else None,
        timeout=60,
    )


def evaluate(prompt):
    body = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": "My loop counts the first ticket twice."},
            {"role": "assistant", "content": '{"question":"Which steps touch the ticket when there is only one?"}'},
            {"role": "user", "content": prompt},
        ],
        "think": False,
        "format": SCHEMA,
        "stream": True,
        "keep_alive": "15s",
        "options": {"num_ctx": 2048, "num_predict": 192, "temperature": 0},
    }
    start = time.monotonic()
    first = None
    chunks = []
    with request("chat", body) as stream:
        for line in stream:
            event = json.loads(line)
            if "error" in event:
                raise RuntimeError(event["error"])
            content = event.get("message", {}).get("content")
            if content:
                first = first or time.monotonic()
                chunks.append(content)
            if event.get("done"):
                break
    elapsed = time.monotonic() - start
    print(f"elapsed {elapsed:.3f}s")
    if first is None or not event.get("done") or event.get("done_reason") == "length":
        raise ValueError("incomplete response")
    response = json.loads("".join(chunks))
    question = response.get("question") if isinstance(response, dict) else None
    if not isinstance(question, str) or set(response) != {"question"}:
        raise ValueError("unexpected response schema")
    question = question.strip()
    if (not question.endswith("?") or question.count("?") != 1
            or not 8 <= len(question) <= 180 or question.casefold() in prompt.casefold()
            or any(mark in question for mark in ("\n", "`", "{", "}"))):
        raise ValueError(f"question failed basic screening ({len(question)} characters, {question.count(chr(63))} question marks)")
    print(f"first {first-start:.3f}s total {elapsed:.3f}s | {question}")


if __name__ == "__main__":
    with request("ps") as stream:
        if json.load(stream)["models"]:
            raise SystemExit("Another model is loaded. Retry when idle.")
    for name, prompt in SCENARIOS.items():
        print(name, flush=True)
        try:
            evaluate(prompt)
        except ValueError as error:
            print("Rejected:", error)
    with request("ps") as stream:
        for model in json.load(stream)["models"]:
            if model["name"] == MODEL:
                print(MODEL, model["size"], "bytes allocated")
