# ohms_math.py

def calculate_voltage(current: float, resistance: float) -> float:
    """Calculates V = I * R"""
    return current * resistance
    
def calculate_current(voltage: float, resistance: float) -> float:
    """Calculates I = V / R"""
    # Fixed: Changed capital 'O' to number 0
    if resistance == 0:
        raise ZeroDivisionError("Resistance cannot be zero.")
    return voltage / resistance
    
def calculate_resistance(voltage: float, current: float) -> float:
    """Calculates R = V / I"""
    # Fixed: Changed capital 'O' to number 0
    if current == 0:
        raise ZeroDivisionError("Current cannot be zero.")
    return voltage / current
