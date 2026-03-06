import ollama

response = ollama.chat(
    model = 'llama3',
    messages=[
        { "role": "system","content": "You are a strict teacher. Be concise."},
        { "role": "user","content": "Explain BFS"},
        { "role": "assistant","content": "Include the previous discusision"},
    ]
)

# print("Without System Prompt: " +response['message']['content'])
# print("With System Prompt: " +response['message']['content'])
print("With assistant: " +response['message']['content'])