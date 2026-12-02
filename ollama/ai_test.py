import ollama

response = ollama.chat(
    model="qwen3:4b",
    messages=[
        {
            "role": "user",
            "content": "Explain OSPF in simple words"
        }
    ]
)

print(response.message.content)