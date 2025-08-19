#!/bin/bash

# This is build_docker.sh

# Function to build the Docker container called lightbar-simulator
build_container() {
  sudo docker build -t lightbar-simulator .
}

# Build the Docker container
build_container
