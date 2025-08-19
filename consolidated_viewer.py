from flask import Flask, render_template
from flask_socketio import SocketIO
import requests
import argparse

app = Flask(__name__)
socketio = SocketIO(app)

# Define the default start and end ports
DEFAULT_START_PORT = 5000
DEFAULT_END_PORT = 5001
DEFAULT_HOST = '0.0.0.0'

parser = argparse.ArgumentParser(description='Flask App for Aggregating Lightbars')
parser.add_argument('--start-port', type=int, default=DEFAULT_START_PORT, help='Starting port number for the Lightbar ')
parser.add_argument('--end-port', type=int, default=DEFAULT_END_PORT, help='Ending port number for the lightbar')
parser.add_argument('--host', type=str, default=DEFAULT_HOST, help='Host address for Simulated Lightbars')
args = parser.parse_args()

# Define the range of ports
port_range = range(args.start_port, args.end_port + 1)

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('get_status')
def get_status():
    aggregated_data = {}
    
    # Fetch status data from each port in the range
    for port in port_range:
        url = f'http://{args.host}:{port}/api/status?format=json'
        try:
            response = requests.get(url)
            data = response.json()
            aggregated_data[f'Simulated Lightbar {args.host}:{port}'] = data
        except Exception as e:
            aggregated_data[f'Simulated Lightbar {args.host}:{port}'] = {'Error': str(e)}

    socketio.emit('update_status', aggregated_data, namespace='/')

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=10002,  allow_unsafe_werkzeug=True)
