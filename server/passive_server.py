import os
import time
import json
from flask import Flask, jsonify, request
from flask_cors import CORS

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# --- Server State Management ---
SERVER_PORT = 5001
STATUS_FILE = 'shared_status.json'

def get_status():
    """Reads the shared status file to determine if this server is active."""
    if os.path.exists(STATUS_FILE):
        with open(STATUS_FILE, 'r') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return {'active_port': None}
    return {'active_port': None}

def is_active():
    """Checks if the current server's port is the active one."""
    status = get_status()
    return status.get('active_port') == SERVER_PORT

@app.route('/api/data', methods=['POST'])
def process_data():
    """Endpoint to process data, only if this server is active."""
    if not is_active():
        print(f"Request received on passive server ({SERVER_PORT}). Rejecting.")
        return jsonify({'error': 'The server is in passive mode. Please wait for failover.'}), 503

    try:
        data = request.json
        print(f"Passive server processed data: {data}")
        return jsonify({'message': 'Data processed successfully by passive server!'}), 200
    except Exception as e:
        print(f"Error processing data: {e}")
        return jsonify({'error': 'Internal server error.'}), 500

@app.route('/heartbeat', methods=['GET'])
def heartbeat():
    """Endpoint for the monitor to check server health."""
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    print(f"Starting passive server on port {SERVER_PORT}...")
    app.run(port=SERVER_PORT, debug=False)
