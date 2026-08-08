from netmiko import ConnectHandler

switches = [
    {"device_type": "cisco_ios", "host":"192.168.1.10", "username": "admin", "password": "cisco"},
    {"device_type": "cisco_ios", "host":"192.168.1.11", "username": "admin", "password": "cisco"},
    {"device_type":"cisco_ios", "host":"192.168.1.12", "username":"admin", "password":"cisco"}
]

vlan_commands= [
    "vlan 10", "name Manage_Vlan"
]

for switch in switches:
    ip = switch["host"]
    
    try:
        connection = ConnectHandler(**switch)

        prompt = connection.find_prompt()
        hostname = prompt.replace("#", "").replace(">", "")

        output = connection.send_config_set(vlan_commands)

        connection.save_config()

        connection.disconnect()
        
    except Exception as e:
        print(f"Failed to connect to {ip}: {e}")

