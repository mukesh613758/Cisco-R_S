
import ollama
from netmiko import ConnectHandler
from getpass import getpass

# Step 1: Connect to Cisco Router

router = ConnectHandler(
    host="192.168.59.136",
    username="auto",
    password=getpass("Router password: "),
    device_type="cisco_ios",
    conn_timeout=15
)

print("SSH connection successful", flush=True)


# Step 2: Define network troubleshooting tools

def check_bgp() -> str:
    """Check BGP neighbor status."""
    return router.send_command("show ip bgp summary")


def check_interface() -> str:
    """Check router interface status."""
    return router.send_command("show ip interface brief")


def check_ospf() -> str:
    """Check OSPF neighbor status."""
    return router.send_command("show ip ospf neighbor")


def check_route() -> str:
    """Check IP routing table."""
    return router.send_command("show ip route")


# Step 3: Available tools for AI

tools = {
    "check_bgp": check_bgp,
    "check_interface": check_interface,
    "check_ospf": check_ospf,
    "check_route": check_route
}


# Step 4: Provide instructions to AI

messages = [
    {
        "role": "system",
        "content": """
        You are a Cisco network troubleshooting engineer.
        Select appropriate tools to investigate the issue.
        Analyze actual router output.
        Identify possible root cause and recommend a solution.
        Do not modify router configuration.
        """
    },
    {
        "role": "user",
        "content": input("Enter network problem: ")
    }
]


# Step 5: Connect to Ollama and execute AI agent

try:

    for step in range(5):

        print("\nAI is analyzing...", flush=True)

        response = ollama.chat(
            model="qwen3:4b",
            messages=messages,
            tools=list(tools.values()),
            think=False
        )

        messages.append(response.message)

        if not response.message.tool_calls:
            print("\nAI Analysis:")
            print(response.message.content)
            break

        for call in response.message.tool_calls:

            name = call.function.name

            print("AI selected tool:", name)

            if name in tools:
                output = tools[name]()
            else:
                output = "Tool not permitted"

            print(output)

            messages.append({
                "role": "tool",
                "tool_name": name,
                "content": output
            })

    else:
        print("Maximum troubleshooting steps reached.")

finally:
    router.disconnect()
    print("\nRouter disconnected")
