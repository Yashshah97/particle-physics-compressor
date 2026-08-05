import unittest
from particle_physics_compressor import compression

class TestCompression(unittest.TestCase):
    def test_ParticleEncoder_init(self):
        encoder = compression.ParticleEncoder()
        self.assertEqual(encoder._charge_bits, 8)
        self.assertEqual(encoder._energy_bits, 16)

    def test_ParticleEncoder_encode_charge_fixed_size(self):
        encoder = compression.ParticleEncoder(charge_bits=8)
        encoded_charge = encoder.encode_charge(127)
        self.assertEqual(encoded_charge, 127)

    def test_ParticleEncoder_encode_energy_fixed_size(self):
        encoder = compression.ParticleEncoder(energy_bits=16)
        encoded_energy = encoder.encode_energy(65535)
        self.assertEqual(encoded_energy, 65535)

    def test_ParticleEncoder_encode_particle(self):
        encoder = compression.ParticleEncoder()
        encoded_particle = encoder.encode_particle(1, 2)
        self.assertEqual(encoded_particle & ((1 << 8) - 1), 1)
        self.assertEqual((encoded_particle >> 8) & ((1 << 16) - 1), 2)

if __name__ == '__main__':
    unittest.main()
