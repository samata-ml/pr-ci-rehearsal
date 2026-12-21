import unittest

import app


class Case11Test(unittest.TestCase):
    def test_greet_names_the_case(self):
        self.assertEqual(app.greet("case 11"), "Hello, case 11")
