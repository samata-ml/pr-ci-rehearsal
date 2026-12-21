"""Run the rehearsal tests. Zero tests, a failure or a crash fails."""
import sys
import unittest

suite = unittest.defaultTestLoader.discover("tests", top_level_dir=".")
if suite.countTestCases() == 0:
    print("FAIL verify: no tests collected")
    sys.exit(1)
result = unittest.TextTestRunner(verbosity=2).run(suite)
sys.exit(0 if result.wasSuccessful() else 1)
