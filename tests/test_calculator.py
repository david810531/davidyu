import unittest

from calculator import CalculatorError, calculate


class CalculatorTests(unittest.TestCase):
    def test_addition_and_precedence(self):
        self.assertEqual(calculate("2 + 3 * 4"), 14)

    def test_parentheses(self):
        self.assertEqual(calculate("(2 + 3) * 4"), 20)

    def test_division(self):
        self.assertEqual(calculate("9 / 2"), 4.5)

    def test_unary_minus(self):
        self.assertEqual(calculate("-5 + 2"), -3)

    def test_power_and_modulo(self):
        self.assertEqual(calculate("2 ** 3 + 10 % 4"), 10)

    def test_divide_by_zero_raises_clear_error(self):
        with self.assertRaisesRegex(CalculatorError, "Cannot divide by zero"):
            calculate("1 / 0")

    def test_rejects_names(self):
        with self.assertRaisesRegex(CalculatorError, "Only numbers"):
            calculate("hello + 1")

    def test_rejects_empty_expression(self):
        with self.assertRaisesRegex(CalculatorError, "empty"):
            calculate("   ")


if __name__ == "__main__":
    unittest.main()
