import unittest

import app


class Case10Test(unittest.TestCase):
    def test_greet_names_the_case(self):
        self.assertEqual(app.greet("case 10"), "Hello, case 10")
