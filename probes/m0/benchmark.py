"""Single local synthetic hint, with first-token timing and model allocation."""
import json
import time
import urllib.request

def request(path, body=None):
    return urllib.request.urlopen("http://127.0.0.1:11434/api/" + path,
        data=json.dumps(body).encode() if body else None, timeout=60)

if json.load(request("ps"))["models"]:
    raise SystemExit("Another model is loaded. Retry when idle.")

prompt = """Practice interviewer. Level 1 only. Ask one short guiding question.
No pattern names, implementation, pseudocode or answer. The learner needs
the largest increase between two readings in chronological order.
They compare every earlier reading with each new one in nested loops.
They ask: What repeated work should I think about?"""
start = time.monotonic()
first = None
with request("generate", dict(model="qwen3:4b", prompt=prompt, think=False,
        format={"type":"object","properties":{"question":{"type":"string"}},
        "required":["question"],"additionalProperties":False}, stream=True, keep_alive="15s", options=dict(num_ctx=2048, num_predict=96,
        temperature=0))) as stream:
    for line in stream:
        event = json.loads(line)
        if event.get("response"):
            first = first or time.monotonic()
            print(event["response"], end="", flush=True)
print()
if not first or not event.get("done"):
    raise SystemExit("Incomplete generation")
print("first token / total seconds", round(first-start, 3), round(time.monotonic()-start, 3))
for model in json.load(request("ps"))["models"]:
    print(model["name"], model["size"], "bytes allocated")
