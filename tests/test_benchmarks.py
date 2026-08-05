import unittest
from particle_physics_compressor import benchmarks

class TestBenchmarks(unittest.TestCase):

    def test_calculate_ratio(self):
        self.assertEqual(benchmarks.calculate_ratio(100, 50), 2)
        self.assertEqual(benchmarks.calculate_ratio(0, 50), float('inf'))
        self.assertEqual(benchmarks.calculate_ratio(100, 0), float('inf'))

    def test_calculate_ratio_percent(self):
        self.assertEqual(benchmarks.calculate_ratio_percent(100, 50), 50.0)
        self.assertEqual(benchmarks.calculate_ratio_percent(0, 50), 0.0)
        self.assertEqual(benchmarks.calculate_ratio_percent(100, 0), float('inf'))

    def test_compare_benchmarks(self):
        benchmark_results = {'method1': [2, 3, 4], 'method2': [5, 6, 7]}
        with unittest.mock.patch('builtins.print') as mock_print:
            benchmarks.compare_benchmarks(benchmark_results)
            self.assertEqual(mock_print.call_count, 2)

    def test_run_benchmark(self):
        data = b'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.'
        with unittest.mock.patch('builtins.print') as mock_print:
            benchmarks.run_benchmark(lambda x: x)
            self.assertEqual(mock_print.call_count, 4)

if __name__ == '__main__':
    unittest.main()
