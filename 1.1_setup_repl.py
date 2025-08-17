"""
Chapter 1.1 — Setup & REPL

Concepts:
- Python installation (python.org, Anaconda, pyenv)
- PATH setup
- Virtual environments: venv, conda
- REPL (Read-Eval-Print Loop)
- Running .py scripts from terminal

Terminology:
- REPL: Interactive shell (Read → Eval → Print → Loop)
- PATH: Environment variable that lets you run python anywhere
- Virtual Environment: Isolated project-specific Python installation
- Activation: Switching into a specific environment
"""

import os
import subprocess
import sys

# --- Python Version & PATH ---
print("\n--- Python Environment Info ---")
print("Python executable:", sys.executable)
print("Python version:", sys.version)

# --- Virtual Environment Concept (Simulated) ---
print("\n--- Virtual Environment Concept ---")
print("Create venv: python -m venv .venv")
print("Activate (Windows): .venv\\Scripts\\activate")
print("Activate (Linux/Mac): source .venv/bin/activate")

# --- Conda Example (Commands only) ---
print("\n--- Conda Example ---")
print("Create: conda create --name myenv python=3.12")
print("Activate: conda activate myenv")

# --- REPL Demo ---
print("\n--- REPL Demo (Interactive mode) ---")
print("Run `python` in terminal, type code directly, exit with Ctrl+D / Ctrl+Z")

# Quick REPL simulation
print(">>> 2 + 3")
print(2 + 3)
print(">>> 'Hello ' + 'World'")
print("Hello " + "World")

# --- Running a Script ---
print("\n--- Running a Script ---")
print("From terminal: python script.py")

# Example: run another Python script using subprocess
print("\nSimulating running another script from Python:")
with open("hello_script.py", "w") as f:
    f.write("print('Hello from another script!')\n")

subprocess.run([sys.executable, "hello_script.py"])

# Cleanup
os.remove("hello_script.py")
