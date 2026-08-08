from netmiko import ConnectHandler
from datetime import datetime

devices = [
{"device_type": "cisco_ios", "host": "192.168.1.10", "username":"admin", "password":"cisco"},
{"device_type": "cisco_ios", "host": "192.168.1.11", "username":"admin", "password":"cisco"},
{"device_type": "cisco_ios", "host": "192.168.1.12", "username":"admin", "password":"cisco"},
{"device_type": "cisco_ios", "host": "192.168.1.1", "username":"admin", "password":"cisco"},
{"device_type": "cisco_ios", "host": "192.168.1.2", "username":"admin", "password":"cisco"},
]

current_time = datetime.now().strftime("%d-%m-%Y_%H-%M")

print("Automated Backup starts...\n")

for device in devices:
    ip = device["host"]
    print(f"Connecting to {ip}...")

    try:
        connection = ConnectHandler(**device)
        prompt = connection.find_prompt()

        hostname = prompt.replace("#", "").replace(">", "")
        print(f" Connected to {hostname}. Extracting the configuration...")

        output = connection.send_command("show running-config")

        file_name = f"{hostname}_backup_{current_time}.txt"

        with open(file_name, "w") as file:
            file.write(output)

        print(f" Success! Saved as: {file_name}\n")

        connection.disconnect()

    except Exception as e:
        print(f" Failed to connect to {ip}: {e}\n")


print("The backup was done to all the devices!")




