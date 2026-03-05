import sys
import os

print("--- Python Environment Check ---")
print(f"Python Executable: {sys.executable}")
print(f"Python Version: {sys.version}")

try:
    import matplotlib
    print(f"Matplotlib Version: {matplotlib.__version__}")
    print(f"Matplotlib Path: {matplotlib.__file__}")
    
    import matplotlib.pyplot as plt
    print("Successfully imported matplotlib.pyplot")
except ImportError as e:
    print(f"Error: {e}")

print("\n--- Site Packages Path ---")
for path in sys.path:
    if 'site-packages' in path:
        print(path)
