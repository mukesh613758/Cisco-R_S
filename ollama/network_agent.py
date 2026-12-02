
import ollama
def check_bgp() -> str:
    """Check BGP neighbor status."""

    return "Neighbor 10.1.1.2 is in Active state"

def check_interface() -> str:
    """Check router interface status."""
    return "GigabitEthernet0/1 is administratively down"


tools = {
    "check_bgp": check_bgp,
    "check_interface": check_interface
}

messages = [
    {
        "role": "system",
        "content": "You are a network troubleshooting agent. "
                   "Use available tools to investigate faults "
                   "and recommend a solution. "
                   "Do not change any configuration."
    },
    {
        "role": "user",
        "content": input("Enter network problem: ")
    }
]

for step in range(5):

    response = ollama.chat(
        model="qwen3:4b",
        messages=messages,
        tools=list(tools.values())
    )

    messages.append(response.message)

    if not response.message.tool_calls:
        print(response.message.content)
        break

    for call in response.message.tool_calls:

        name = call.function.name

        print("AI selected tool:", name)

        if name in tools:
            output = tools[name]()
        else:
            output = "Tool not permitted"

        print("Tool output:", output)

        messages.append({
            "role": "tool",
            "tool_name": name,
            "content": output
        })

else:
    print("Maximum troubleshooting steps reached")
