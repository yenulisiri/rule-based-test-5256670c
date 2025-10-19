import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI  # Import actual classes from main.py


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_two_positive_floats(self):
        result = self.calculator.add(2.5, 3.7)
        self.assertEqual(result, 6.2)
        self.assertEqual(self.calculator.getResult(), 6.2)

    def test_add_positive_and_negative_floats(self):
        result = self.calculator.add(5.0, -2.0)
        self.assertEqual(result, 3.0)
        self.assertEqual(self.calculator.getResult(), 3.0)

    def test_subtract_two_positive_floats(self):
        result = self.calculator.subtract(10.5, 5.2)
        self.assertEqual(result, 5.3)
        self.assertEqual(self.calculator.getResult(), 5.3)

    def test_subtract_larger_from_smaller(self):
        result = self.calculator.subtract(2.5, 7.8)
        self.assertEqual(result, -5.3)
        self.assertEqual(self.calculator.getResult(), -5.3)

    def test_multiply_two_positive_floats(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_positive_and_negative_float(self):
        result = self.calculator.multiply(3.0, -2.0)
        self.assertEqual(result, -6.0)
        self.assertEqual(self.calculator.getResult(), -6.0)

    def test_divide_two_positive_floats(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_by_positive(self):
        result = self.calculator.divide(-10.0, 2.0)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_get_result(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_handle_overflow(self):
        result = self.calculator.add(1.7976931348623157e+308, 1.7976931348623157e+308)
        self.assertEqual(self.calculator.getResult(), float('inf'))

    def test_maintain_floating_point_precision_add(self):
        result = self.calculator.add(1.123456789, 2.987654321)
        self.assertAlmostEqual(result, 4.11111111, places=8)

    def test_maintain_floating_point_precision_multiply(self):
        result = self.calculator.multiply(2.2, 3.3)
        self.assertAlmostEqual(result, 7.26, places=2)


class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '2.5', '3.7', '6'])
    @patch('builtins.print')
    def test_addition_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("2.5 + 3.7 = 6.2")

    @patch('builtins.input', side_effect=['2', '10.5', '5.2', '6'])
    @patch('builtins.print')
    def test_subtraction_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("10.5 - 5.2 = 5.3")

    @patch('builtins.input', side_effect=['3', '2.5', '4.0', '6'])
    @patch('builtins.print')
    def test_multiplication_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("2.5 * 4.0 = 10.0")

    @patch('builtins.input', side_effect=['4', '10.0', '2.0', '6'])
    @patch('builtins.print')
    def test_division_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("10.0 / 2.0 = 5.0")

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_clear_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Calculator cleared. Result is 0.0")

    @patch('builtins.input', side_effect=['4', '10.0', '0.0', '6'])
    @patch('builtins.print')
    def test_division_by_zero_via_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Error: Cannot divide by zero")

    @patch('builtins.input', side_effect=['1', 'abc', '2.0', '6'])
    @patch('builtins.print')
    def test_invalid_number_input(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Invalid input. Please enter a valid number.")

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_invalid_menu_choice(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Invalid choice. Please enter a number between 1 and 6.")

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_exit_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Goodbye!")

    @patch('builtins.input', side_effect=['1', '2.5', '3.7', '1', '5', '3', '6'])
    @patch('builtins.print')
    def test_return_to_main_menu_after_operation(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call(f"Current Result: {self.calculator.getResult()}")

if __name__ == '__main__':
    unittest.main()