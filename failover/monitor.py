import os
import time
import json
import requests
import threading
from flask import Flask, jsonify

app = Flask(__name__)

# --- Server Status Configuration ---
SERVER_PORTS = [5000, 5001]
ACTIVE_SERVER_PORT = 5000 # This is the primary server
PASSIVE_SERVER_PORT = 5001 # This is the backup server
STATUS_FILE = 'shared_status.json'
status_lock = threading.Lock()

def get_status():
    """Reads the shared status file."""
    with status_lock:
        if os.path.exists(STATUS_FILE):
            with open(STATUS_FILE, 'r') as f:
                try:
                    return json.load(f)
                except json.JSONDecodeError:
                    return {'active_port': None}
        else:
            # Initialize status file if it doesn't exist
            initial_status = {'active_port': ACTIVE_SERVER_PORT, 'last_heartbeat': time.time()}
            with open(STATUS_FILE, 'w') as f:
                json.dump(initial_status, f)
            return initial_status

def update_status(new_status):
    """Updates the shared status file."""
    with status_lock:
        with open(STATUS_FILE, 'w') as f:
            json.dump(new_status, f)

def check_heartbeat(port):
    """Pings a server to check if it's healthy."""
    try:
        # Use a short timeout to fail fast
        response = requests.get(f'http://127.0.0.1:{port}/heartbeat', timeout=2)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False

def server_monitor():
    """The main monitoring loop with failover and failback logic."""
    while True:
        status = get_status()
        active_port = status.get('active_port')
        
        # Scenario 1: The current active server is down. Initiate failover.
        if active_port and not check_heartbeat(active_port):
            print(f"Server on port {active_port} is unreachable. Initiating failover.")
            
            new_active_port = next((port for port in SERVER_PORTS if port != active_port), None)
            
            if new_active_port:
                print(f"!!! SERVER SWITCH: Old Active: {active_port}, New Active: {new_active_port} !!!")
                new_status = {'active_port': new_active_port, 'last_heartbeat': time.time()}
                update_status(new_status)
            else:
                print("No other server ports available for failover. All servers are down.")
        
        # Scenario 2: The system is in a failed-over state (passive is active). Check if primary is back.
        elif active_port == PASSIVE_SERVER_PORT:
            if check_heartbeat(ACTIVE_SERVER_PORT):
                print(f"Primary server on port {ACTIVE_SERVER_PORT} is back online. Initiating failback.")
                new_status = {'active_port': ACTIVE_SERVER_PORT, 'last_heartbeat': time.time()}
                update_status(new_status)
                print(f"!!! SERVER SWITCH: Active server switched back to primary port {ACTIVE_SERVER_PORT} !!!")
            else:
                print(f"Monitoring failover server on port: {active_port}. Primary server is still offline.")
        
        # Scenario 3: The primary server is active and healthy. Continue monitoring.
        else:
            print(f"Monitoring primary server on port: {active_port}. Server is healthy.")
            
        time.sleep(5)  # Check every 5 seconds

# Start the monitoring in a separate thread
monitor_thread = threading.Thread(target=server_monitor, daemon=True)
monitor_thread.start()

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    print("Starting server monitor on port 5002...")
    app.run(port=5002, debug=False, host='0.0.0.0')

