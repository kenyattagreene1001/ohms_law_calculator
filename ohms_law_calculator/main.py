import ohms_math

def get_input(prompt: str) -> float:
    while True:
        try:
            val = float(input(prompt))
            if val < 0:
                print("Please enter a positive value.")
                continue
            return val
        except ValueError:
            print("Invalid input. Please enter a numerical value.")
            
def run_calculator():
    while True: # Added loop so the program doesn't close immediately
        print("\n--- Ohm's Law Calculator ---")
        print("1. Find Voltage (V)")
        print("2. Find Current (I)")
        print("3. Find Resistance (R)")
        print("4. Exit")
        
        choice = input("Select (1-4): ")
        
        if choice == '4':
            print("Goodbye!")
            break

        try:
            if choice == '1':
                i = get_input("Amps (I): ")
                r = get_input("Ohms (R): ")
                print(f">> Result: {ohms_math.calculate_voltage(i, r):.2f} Volts")
            elif choice == '2':
                v = get_input("Volts (V): ")
                r = get_input("Ohms (R): ")
                print(f">> Result: {ohms_math.calculate_current(v, r):.2f} Amps")
            elif choice == '3':
                v = get_input("Volts (V): ")
                i = get_input("Amps (I): ")
                print(f">> Result: {ohms_math.calculate_resistance(v, i):.2f} Ohms")
            else:
                print("Invalid selection. Please try again.")
        except ZeroDivisionError as e:
            print(f"Math Error: {e}")

if __name__ == "__main__":
    run_calculator()
