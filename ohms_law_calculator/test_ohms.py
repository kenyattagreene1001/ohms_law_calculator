# test_ohms.py
import ohms_math
import unittest

class TestOhmsLaw(unittest.TestCase):
    
    def test_voltage(self):
        # Test 2 Amps * 10 Ohms = 20 Volts
        self.assertEqual(ohms_math.calculate_voltage(2, 10), 20)
        
    def test_current_zero_resistance(self):
        # Ensure it correctly raises an error when dividing by zero
        with self.assertRaises(ZeroDivisionError):
            # Fixed: Changed the letter 'O' to the number '0'
            ohms_math.calculate_current(10, 0)
            
if __name__ == "__main__":
    unittest.main()
