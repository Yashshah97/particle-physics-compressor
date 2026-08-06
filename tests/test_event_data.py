"""Smoke tests for event_data."""
import unittest

from particle_physics_compressor import event_data


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(event_data, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(event_data) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
