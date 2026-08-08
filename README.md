# Cisco Network Automation with Python & Netmiko

## Project Overview
This repository contains a beginner-to-intermediate network automation project demonstrating how to manage, configure, and back up Cisco IOS devices using Python and the Netmiko library. 

The project was designed to eliminate repetitive manual tasks in a network environment, showcasing the transition from traditional CLI management to modern network programmability.

## Network Topology
The underlying network topology was built and verified using Cisco Packet Tracer. It consists of:
* 3 Cisco Switches (Layer 2 connectivity and VLAN management)
* 2 Cisco Routers (Layer 3 routing)
* Proper IP addressing and domain names configured on all devices
* RSA crypto keys and SSH enabled for secure remote access

*Note: While the network logic was designed in Packet Tracer, these Python scripts are intended for use on physical Cisco hardware or advanced network emulators (like GNS3 or EVE-NG) that support native SSH traffic from the host machine.*

## Scripts Included

### 1. single_connect.py
A foundational script that establishes a basic SSH connection to a single Cisco switch, retrieves the running configuration, and prints it to the console. 

### 2. automated_backup.py
A robust automation script that iterates through a list of network devices (Switches and Routers). It automatically:
* Connects via SSH to each device.
* Extracts the current `running-config`.
* Generates a dynamic timestamp.
* Saves the configuration locally into organized `.txt` files (e.g., `Switch0_backup_08-08-2026_18-55.txt`).
* Utilizes error handling (Try/Except) to ensure the script continues running even if one device is unreachable.

### 3. vlan_config.py
A configuration deployment script that pushes changes to multiple devices simultaneously. It uses Netmiko's `send_config_set` method to automatically create VLAN 10 (Manage_Vlan) across all switches and saves the configuration to the startup memory.

## Technologies Used
* Python 3.x
* Netmiko (Multi-vendor library to simplify Paramiko SSH connections to network devices)
* Cisco IOS 

## How to Run
1. Clone this repository to your local machine.
2. Install the required Python dependencies:
   ```bash
   pip install netmiko