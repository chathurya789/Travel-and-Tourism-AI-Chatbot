import os
import sys
from flask import Flask
from app import app

def check_environment():
    try:
        # Check only essential dependencies
        import flask
        import pandas
        return True
    except ImportError as e:
        print(f"Missing required package: {e.name}")
        return False

if __name__ == '__main__':
    if not check_environment():
        print("\nPlease run: pip install Flask pandas")
        sys.exit(1)

    print("\nStarting Flask application in debug mode...")
    print("Access the chatbot at: http://127.0.0.1:5000")
    print("Press Ctrl+C to stop the server\n")
    
    try:
        app.run(debug=True, host='127.0.0.1', port=5000)
    except Exception as e:
        print(f"error starting the server: {e}")