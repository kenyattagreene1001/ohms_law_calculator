# Ohm's Law Calculator

A modular Python-base calculator for Oms's law ($V = I \times R$). This project demonstrates clean code principles , including the seperation of business logic from the user interface and automated unit testing.

## Features
- ** Calculates Voltage (V):** Determine potential differences.
- ** Calculates Current (I):** Determine flow of electricity with zero-devision protection
- ** Calculates Resistance (R):** Determine resistance with zero-division protection
- ** Input Validation:** Handles non-numeric entries gracefully.
- ** Unit Tested:** Includes a test suite to ensure mathematical accuracy.

## Project Structure
- 'ohms_math.py': The "Core Logic" containing mathematical functions.
- 'main.py': The "CLI Interface" for user interface
- 'test_ohms.py': Automated unit test using Python's 'unittest' framework.

## Usage
1. ** Run the Calculator: **
'''bash
python main.py