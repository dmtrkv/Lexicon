import ollama

r = ollama.chat(model="llama3.2:1b", messages=[{"role": "user", "content": "Say hello!"}])
print(r.message.content)