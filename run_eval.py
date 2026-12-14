import requests, json, time

with open("prompts.json") as f:
    prompts = json.load(f)

results = []
for i, p in enumerate(prompts):
    r = requests.post("http://localhost:11434/api/generate", json={
        "model": "llama3.1:8b",
        "prompt": p,
        "stream": False,
        "options": {"num_thread": 12, "num_ctx": 4096}
    })
    out = r.json()["response"]
    results.append({"id": i, "prompt": p, "response": out})
    print(f"[{i+1}/{len(prompts)}] done")
    time.sleep(1)

with open("results.json", "w") as f:
    json.dump(results, f, indent=2)
print("\nDone. Results saved to results.json")   