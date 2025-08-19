# Sim_test

Sim_test is a Flask-based simulator for lightbar devices, providing a web interface and API endpoints for status and control. It supports aggregation and visualization of multiple simulated lightbars.

## Features

- Simulate multiple lightbars with customizable status and color.
- Web UI for real-time status monitoring.
- REST API for status and control.
- Docker support for easy deployment.

## Project Structure

- `consolidated_viewer.py`: Aggregates and displays status from multiple simulated lightbars.
- `simulator_lightbars_flashe.py`: Simulates a single lightbar with API and web UI.
- `templates/`: HTML templates for the web interface.
- `requirements.txt`: Python dependencies.
- Shell scripts for running, stopping, and managing the simulator.

## Setup

1. Clone the repository:
   ```sh
   git clone https://github.com/yourusername/sim_test.git
   cd sim_test
   ```

2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

3. Run the simulator:
   ```sh
   python simulator_lightbars_flashe.py
   ```

4. Run the consolidated viewer:
   ```sh
   python consolidated_viewer.py
   ```

## Docker

To run with Docker:
```sh
docker build -t sim_test .
docker run -p 5000:5000 sim_test
```

## License

[MIT](LICENSE)
