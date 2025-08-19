#!/bin/bash

url1="http://192.168.127.31:5009/api/control?color=94444&buzzer=0&flashe=00000"
url2="http://192.168.127.31:5009/api/control?color=04444&buzzer=0&flashe=00000"

while true; do
    # Send the first request
    echo "Sending GET request to $url1"
    curl -X GET "$url1"
    echo

    sleep 10  # Wait for 20 seconds

    # Send the second request
    echo "Sending GET request to $url2"
    curl -X GET "$url2"
    echo

    sleep 10  # Wait for 20 seconds
done
