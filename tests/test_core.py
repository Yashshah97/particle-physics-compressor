import unittest
from particle_physics_compressor import core

class TestCoreModule(unittest.TestCase):
    def test_compress_event(self):
        event_data = {'particles': [{'id': 1, 'momentum': [1.0, 2.0, 3.0]}, {'id': 2, 'momentum': [4.0, 5.0, 6.0]}]}
        self.assertIsInstance(core.compress_event(event_data), bytes)

    def test_benchmark_compression_ratio(self):
        event_data = {'particles': [{'id': 1, 'momentum': [1.0, 2.0, 3.0]}, {'id': 2, 'momentum': [4.0, 5.0, 6.0]}]}
        self.assertGreater(core.benchmark_compression_ratio(event_data), 0)

if __name__ == '__main__':
    unittest.main()
