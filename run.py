import subprocess
import sys
import os

def install_requirements():
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        return True
    except Exception as e:
        print(f"Error installing requirements: {str(e)}")
        return False

def main():
    if install_requirements():
        print("\nStarting the chatbot application...")
        try:
            # Try importing required packages to verify installation
            import flask
            import pandas
            import torch
            
            # Run the Flask application
            os.environ['FLASK_ENV'] = 'development'
            from app import app
            app.run(host='0.0.0.0', port=5000, debug=True)
            
        except ImportError as e:
            print(f"\nError: Missing required package - {str(e)}")
            print("Please try running the installation again.")
        except Exception as e:
            print(f"\nError starting application: {str(e)}")
    else:
        print("\nFailed to install requirements. Please check your Python installation and try again.")

if __name__ == "__main__":
    main()