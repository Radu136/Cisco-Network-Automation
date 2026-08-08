from netmiko import ConnectHandler

switch_0 = {
    "device_type": "cisco_ios",
    "host": "192.168.1.10",
    "username": "admin",
    "password": "cisco"
}

print("Initializing connection with SW0...")

connection = ConnectHandler(**switch_0)

print("Successfully connected")

output = connection.send_command("show running-config")

print("----SW0 configuration----")

print(output)

connection.disconnect()