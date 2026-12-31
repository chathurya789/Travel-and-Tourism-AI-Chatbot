from flask import Flask
import os
import sys

def check_environment():
    try:
        # Create data directory if it doesn't exist
        os.makedirs('data', exist_ok=True)
        
        # Check if dataset exists
        if not os.path.exists('data/dataset.csv'):
            print("Error: dataset.csv not found in data directory")
            return False
            
        # Check if templates directory exists
        if not os.path.exists('templates'):
            print("Error: templates directory not found")
            return False
            
        # Check if static directory exists
        if not os.path.exists('static'):
            print("Error: static directory not found")
            return False
            
        return True
    except Exception as e:
        print(f"Environment check failed: {str(e)}")
        return False

if __name__ == '__main__':
    if not check_environment():
        sys.exit(1)
        
    print("Starting Flask application...")
    from app import app
    
    try:
        # Try different ports if 5000 is in use
        for port in range(5000, 5010):
            try:
                print(f"Attempting to start server on port {port}")
                app.run(debug=True, port=port)
                break
            except OSError:
                continue
    except Exception as e:
        print(f"Failed to start server: {str(e)}")
        sys.exit(1)