#!/bin/bash

# This file will create n simulated lightbars at user provided IP and n Ports 

# Function to run the container and create simulated lightbars
run_container() {
  sudo docker run -d -p "$ip:$port":5000 --name simulated-lightbar-"$port" lightbar-simulator 
  port=$((port + 1))
}

# Prompt the user for the number of times to run the container
read -p "Enter the number of simulated lightbars to be created: " num_bars

# Check if the input is a positive integer
if ! [[ "$num_bars" =~ ^[1-9][0-9]*$ ]]; then
  echo "Invalid input. Please enter a positive integer."
  exit 1
fi

# Prompt the user for the IP address
read -p "Enter the IP address for simulated lightbars: " ip

# Check if the IP address is valid
if ! [[ "$ip" =~ ^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
  echo "Invalid IP address. Please enter a valid IP address."
  exit 1
fi

# Prompt the user for the starting port number
read -p "Enter the starting port number: " port

# Check if the port is a positive integer
if ! [[ "$port" =~ ^[1-9][0-9]*$ ]]; then
  echo "Invalid port number. Please enter a positive integer."
  exit 1
fi
# Calculate start and end ports
start_port=$port
end_port=$(($port+$num_bars))

# Run the Docker container for the specified number of simulated lightbars
for ((i=1; i<=num_bars; i++)); do
  echo "Running simulated lightbar $i on port $port"
  run_container
done


# Run the docker container for the aggregated view of all the simulated lightbars

echo "Running consolidate lighbars  view  on port 10002"
sudo docker run -d -p "$ip":10002:10002 --name simulated-lightbar-viewer lightbar-simulator python consolidated_viewer.py --start-port "$start_port" --end-port "$end_port" --host "$ip"


echo "Containers are running in the background."


