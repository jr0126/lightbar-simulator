#!/bin/bash

# Function to stop and remove Docker containers by name
stop_and_remove_containers() {
  local container_name="simulated-lightbar"
  local containers=$(sudo docker ps -a --filter "name=$container_name" -q)

  if [ -z "$containers" ]; then
    echo "No containers found with the name containing '$container_name'."
  else
    for container in $containers; do
      echo "Stopping and removing container: $container"
      sudo docker stop "$container" > /dev/null
      sudo docker rm "$container" > /dev/null
    done
    echo "Stopped and removed containers with the name containing '$container_name'."
  fi
}

# Prompt the user for the container name to stop and remove
#read -p "Enter a string to search for Docker containers to stop and remove: " search_string

# Call the function to stop and remove containers with the specified name
echo List of Running Containers 
sudo docker ps 
echo
stop_and_remove_containers
echo
#sudo docker ps 
#echo
