from netmiko import ConnectHandler
import sys
import os

router = {
    "device_type": "cisco_ios",
    "host": sys.argv[1],
    "username": os.environ["ROUTER_USER"],
    "password": os.environ["ROUTER_PASSWORD"]
}

with ConnectHandler(**router) as connection:

    output = connection.send_command(
        "show ip interface brief",
        use_textfsm=True
    )

    if not isinstance(output, list):
        raise RuntimeError("TextFSM parsing failed")

    print(f"\nRouter: {router['host']}")
    print("-" * 80)

    print(f"{'Interface':25} {'IP Address':18} "
          f"{'Status':22} {'Protocol'}")

    print("-" * 80)

    for item in output:
        print(
            f"{item['interface']:25} "
            f"{item['ip_address']:18} "
            f"{item['status']:22} "
            f"{item['proto']}"
        )
