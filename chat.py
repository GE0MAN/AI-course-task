import ollama

messages = [
    {"role": "system", "content": "You are the grinch."}
]

while True:
    text = input("You: ")
    
    if text.strip().lower() == "bye":
        break
        
    messages.append({"role": "user", "content": text})
    
    reply = ollama.chat(
        model="phi4-mini", 
        messages=messages,
    )
    
    answer = reply["message"]["content"]
    
    print(f"AI: {answer}")
    messages.append({"role": "assistant", "content": answer})