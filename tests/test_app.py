import unittest

import app


class GreetTest(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(app.greet("world"), "Hello, world")
