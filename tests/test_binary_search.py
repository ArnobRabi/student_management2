import unittest
from unittest.mock import patch

from binary_search import binary_search, main, parse_integer_list


class ParseIntegerListTests(unittest.TestCase):
    def test_parses_space_and_comma_separated_integers(self):
        self.assertEqual(parse_integer_list("1, 3  5"), [1, 3, 5])

    def test_rejects_empty_list_and_non_integer_values(self):
        for text in ("", "1 two 3"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_integer_list(text)


class BinarySearchTests(unittest.TestCase):
    def test_returns_one_based_position_and_middle_values_for_match(self):
        index, checked = binary_search([2, 4, 6, 8, 10, 12, 14], 8)

        self.assertEqual(index, 3)
        self.assertEqual(checked, [8])

    def test_returns_not_found_trace_when_target_is_absent(self):
        index, checked = binary_search([1, 3, 5, 7, 9], 4)

        self.assertIsNone(index)
        self.assertEqual(checked, [5, 1, 3])

    def test_handles_empty_list(self):
        self.assertEqual(binary_search([], 1), (None, []))


class ConsoleApplicationTests(unittest.TestCase):
    def test_reprompts_for_unsorted_list_and_invalid_target(self):
        user_input = iter(("3, 1, 2", "1, 2, 3", "nope", "2"))
        with patch("builtins.input", side_effect=lambda _prompt: next(user_input)):
            with patch("builtins.print") as output:
                main()

        messages = [call.args[0] for call in output.call_args_list]
        self.assertIn("Invalid list: values must be in ascending order.", messages)
        self.assertIn("Invalid target: enter a whole number.", messages)
        self.assertIn("Target found at position (1-based): 2", messages)
        self.assertEqual(messages.count("Checked middle value: 2"), 1)


if __name__ == "__main__":
    unittest.main()
