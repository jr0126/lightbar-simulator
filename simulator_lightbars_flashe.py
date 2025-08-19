from flask import Flask, request, jsonify, render_template
from flask_socketio import SocketIO, emit
import json
import random

app = Flask(__name__)
socketio = SocketIO(app)

# Color Mapping
color_mapping = {
    '0': "#000000",
    '1': "#FF0000",
    '2': "#FFCC00",
    '3': "#EEFF00",
    '4': "#00FF00",
    '5': "#00BBDD",
    '6': "#0033FF",
    '7': "#CC00DD",
    '8': "#FF00CC",
    '9': "#FFFFFF"
}

# Initial values

initial_input_values = [0, 0, 0, 0, 0, 0, 0, 0]
initial_mode = "SignalTowerMode"
initial_unit_status = [0, 0, 0, 0, 0]
initial_unit_color = ["#000000", "#000000", "#000000", "#000000", "#000000"]
initial_smart_mode = {
    "group": 1,
    "Mute": 0,
    "Stop": 0,
    "Pattern": 31
}
initial_buzzer_pattern = 0

# Fixed values

led_unit_version = "1.02"
lan_unit_version = "2.00"

# Randomly generating MAC addrress of each simulated lightbar
def generate_random_mac():
    mac = [0xaa, 0xcc, 0x88, random.randint(0x00, 0x7f),
           random.randint(0x00, 0xff), random.randint(0x00, 0xff)]
    return ':'.join(map(lambda x: "%02x" % x, mac))

mac_address = generate_random_mac()


# Current values
input_values = initial_input_values
mode = initial_mode
unit_status = initial_unit_status
unit_color = list(initial_unit_color)
smart_mode = initial_smart_mode.copy()
buzzer_pattern = initial_buzzer_pattern


# Show Status on WEBUI
@app.route('/status', methods=['GET'])
def show_status():
    return render_template('status.html',
                           unit_color=unit_color,
                           buzzer_pattern=buzzer_pattern,
                           unit_status=unit_status)


# GET: /api/status
@app.route('/api/status', methods=['GET'])
def get_status():
    # Check if 'format' query parameter is provided and set to 'json'
    if request.args.get('format') == 'json':
        response = {
            "Input": input_values,
            "Mode": mode,
            "Unit_Status": unit_status,
            "Unit_Color": unit_color,
            "Smart_mode": smart_mode,
            "Buzzer_Pattern": buzzer_pattern,
            "LED_Unit_Version": led_unit_version,
            "LAN_Unit_Version": lan_unit_version,
            "MAC_Address": mac_address
        }

        return (jsonify(response), 200, {'Content-Type': 'application/json'})
    else:
        return "Invalid format. Use '/api/status?format=json'", 400


# GET: /api/control
@app.route('/api/control', methods=['GET'])
def update_values():
    # global input_values
    global mode, unit_status, unit_color, smart_mode, buzzer_pattern, led_unit_version, lan_unit_version, mac_address

    color = request.args.get('color')
    buzzer = request.args.get('buzzer')
    flash = request.args.get('flash')
    flashe = request.args.get('flashe')
    clear = request.args.get('clear')

    if color is not None:
        new_colors = [color_mapping[digit]
                      for digit in color if digit in color_mapping]
        unit_color = new_colors
        # input_values = [int(digit) for digit in color]  # Update input_values based on the color string

    if unit_color != ['#000000' for _ in unit_color]:
        unit_status = [1] * len(unit_status)

    elif unit_color == ['#000000' for _ in unit_color]:
        unit_status = [0] * len(unit_status)

    if buzzer is not None:
        buzzer_pattern = int(buzzer)

    if flash == "1":
        if unit_status != [0]:  # If unit_status is not [0]
            unit_status = [2 if status == 1 else status for status in unit_status]

    elif flash == "0":
        if unit_status == [2]:
            unit_status = [1 if status == 2 else status for status in unit_status]

    if flashe is not None and len(flashe) == len(unit_status):
        for i in range(len(unit_status)):
            if flashe[i] == '0':
                if unit_status[i] == 2:
                    unit_status[i] = 1
            elif flashe[i] == '1':
                if unit_status[i] != 0:
                    unit_status[i] = 2

    if clear == "1":
        # input_values = initial_input_values.copy()
        mode = initial_mode
        unit_status = initial_unit_status.copy()
        unit_color = initial_unit_color.copy()
        smart_mode = initial_smart_mode.copy()
        buzzer_pattern = initial_buzzer_pattern

    # Emit status update to connected clients
    socketio.emit('status_update', {'unit_color': unit_color, 'unit_status': unit_status, 'buzzer_pattern': buzzer_pattern}, namespace='/')

    return "Success.", 200


# SocketIO event handler for status updates
@socketio.on('connect')
def handle_connect():
    print('Client connected')

    # Send initial status when client connects
    emit('status_update', {'unit_color': unit_color, 'unit_status': unit_status, 'buzzer_pattern': buzzer_pattern})


if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000, allow_unsafe_werkzeug=True)
