import uvicorn
import os
import sys
import subprocess

current_dir = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    try:
        os.chdir(current_dir)
        print(f"Running from directory: {os.getcwd()}")
        result = subprocess.run(["python", "q_to_u_api.py"], 
                             check=True, 
                             text=True,
                             capture_output=False)
    except Exception as e:
        print(f"Error running API: {e}") 