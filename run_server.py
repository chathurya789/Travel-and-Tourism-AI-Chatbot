import socket
import os
import sys
import psutil
from waitress import serve
from app import app

def is_port_in_use(port):
    for conn in psutil.net_connections():
        if conn.laddr.port == port:
            return True
    return False

def check_port(port):
    try:
        # First check if port is already in use by any process
        if is_port_in_use(port):
            return False
            
        # Double check with socket binding
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind(('127.0.0.1', port))
            return True
    except OSError:
        return False

def find_available_port(start=5000, end=5020):
    for port in range(start, end):
        if check_port(port):
            return port
    return None

def kill_process_on_port(port):
    for proc in psutil.process_iter(['pid', 'name', 'connections']):
        try:
            for conn in proc.connections():
                if conn.laddr.port == port:
                    print(f"Found process using port {port}: {proc.name()} (PID: {proc.pid})")
                    try:
                        proc.terminate()
                        print(f"Successfully terminated process on port {port}")
                        return True
                    except psutil.NoSuchProcess:
                        pass
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return False

def setup_environment():
    # Create necessary directories
    os.makedirs('data', exist_ok=True)
    
    # Create chat history file if it doesn't exist
    if not os.path.exists('data/chat_history.json'):
        with open('data/chat_history.json', 'w') as f:
            f.write('{"saved_chats": [], "current_chat": []}')
    
    return True

if __name__ == '__main__':
    try:
        # Setup environment
        if not setup_environment():
            print("Failed to setup environment")
            sys.exit(1)

        # Find available port
        port = find_available_port()
        if not port:
            print("\nAttempting to free up port 5000...")
            if kill_process_on_port(5000):
                port = 5000
            else:
                print("No available ports found between 5000-5020")
                sys.exit(1)

        print(f"\nStarting server on port {port}")
        print(f"Access the chatbot at: http://127.0.0.1:{port}")
        print("Press Ctrl+C to stop the server\n")

        # Run the server using waitress for better stability
        serve(app, host='127.0.0.1', port=port, threads=4)

    except Exception as e:
        print(f"Error starting server: {str(e)}")
        sys.exit(1)