import ollama

history = []

while True:
    user_input = input("you:")

    history.append({"role":"user", "content":user_input})

    response = ollama.chat(
        model="llama3",
        messages=history
    )

    reply = response['message']['content']

    print("Ai:", reply)

    history.append({"role":"assistant", "content": reply})