#!/bin/bash

# Function to send command
send_command() {
  local url="http://$ip:$port/api/control?color=$color&buzzer=$buzzer&flashe=$flashe"
  curl -X GET "$url"
  port=$((port + 1))
}

# Prompt the user for the number of lightbars to send the command
read -p "Enter the number of lightbars to send the command: " num_lightbars

# Check if the input is a positive integer
if ! [[ "$num_lightbars" =~ ^[1-9][0-9]*$ ]]; then
  echo "Invalid input. Please enter a positive integer."
  exit 1
fi

# Prompt the user for the starting port number
read -p "Enter the starting port number: " port

# Check if the port is a positive integer
if ! [[ "$port" =~ ^[1-9][0-9]*$ ]]; then
  echo "Invalid port number. Please enter a positive integer."
  exit 1
fi

# Prompt the user for the IP address
read -p "Enter the IP address lightbars are binding to: " ip

# Check if the IP address is valid
if ! [[ "$ip" =~ ^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
  echo "Invalid IP address. Please enter a valid IP address."
  exit 1
fi

# Prompt the user for the color, buzzer, and flashe values
read -p "Enter the color value (e.g., 12978): " color
read -p "Enter the buzzer value (0 or 1): " buzzer
read -p "Enter the flashe value (e.g., 10101): " flashe

# Send Command
for ((i=1; i<=num_lightbars; i++)); do
  echo "Sending command to simulated lightbar $i on port $port"
  send_command
done

echo
