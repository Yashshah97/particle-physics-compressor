import unittest
from particle_physics_compressor import encoder

class TestEncoder(unittest.TestCase):
    def test_encoder_init(self):
        encoder.Encoder()
        encoder.Encoder(50)

    def test_encode(self):
        data = [(0, 1, 2), (0.5, 3, 4), (1, 5, 6)]
        encoder = encoder.Encoder()
        compressed_data, index_map = encoder.encode(data)
        self.assertEqual(compressed_data, [[(1, 2), (3, 4)], [(5, 6)]])
        self.assertEqual(index_map, {0: 0, 1: 0, 2: 1})

    def test_decompress(self):
        compressed_data = [[[1, 2], [3, 4]], [[5, 6]]]
        encoder = encoder.Encoder()
        decompressed_data = encoder.decompress(compressed_data)
        self.assertEqual(decompressed_data, [(0, 1, 2), (0.5, 3, 4), (1, 5, 6)])

if __name__ == '__main__':
    unittest.main()
