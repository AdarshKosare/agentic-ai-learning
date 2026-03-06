import ollama
import re

def multiply(a, b):
    return a * b

history = [
    {
        "role": "system",
        "content": """
You are an AI agent.

If user asks multiplication, respond ONLY:
CALL_TOOL: multiply(a, b)
Otherwise answer normally.
"""
    }
]

while True:
    user_input = input("You: ")
    history.append({"role": "user", "content": user_input})

    response = ollama.chat(
        model="llama3",
        messages=history,
        options={"temperature": 0}
    )

    reply = response["message"]["content"]
    print("LLM:", reply)

    # Debug
    print("DEBUG RAW:", reply)

    match = re.search(r"CALL_TOOL\s*:\s*multiply\((\d+),\s*(\d+)\)", reply)

    print("DEBUG MATCH:", match)

    if match:
        a = int(match.group(1))
        b = int(match.group(2))

        result = multiply(a, b)

        print("Answer:", result)

        history.append({"role": "assistant", "content": reply})
        history.append({"role": "assistant", "content": f"Result: {result}"})

    else:
        history.append({"role": "assistant", "content": reply})