import unittest
from particle_physics_compressor import tests_test_encoder

class TestTestEncoderModule(unittest.TestCase):
    def test_module_exists(self):
        self.assertTrue(hasattr(tests_test_encoder, 'encode'))

    def test_encode_function_exists(self):
        self.assertTrue(callable(tests_test_encoder.encode))

    def test_decode_function_exists(self):
        self.assertTrue(callable(tests_test_encoder.decode))

if __name__ == '__main__':
    unittest.main()
