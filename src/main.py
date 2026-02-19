"""
Main application entry point.

This is a sample file to demonstrate the project structure.
Replace with your actual application code.
"""

import os
import sys
from pathlib import Path


def main():
    """Main application function."""
    print("Hello from Python Docker + uv template!")
    print(f"Python version: {sys.version}")
    print(f"Current directory: {Path.cwd()}")

    # Example: Reading environment variables
    env = os.getenv("ENVIRONMENT", "development")
    print(f"Environment: {env}")

    # Add your application logic here
    print("\nReady to build something awesome!")


if __name__ == "__main__":
    main()
