"""
Domain-tuned encoder for particle physics collision event data compression.

This module implements a simple domain-tuned encoder based on the assumption that
collision events are comprised of particles with integer charges and energies.
The encoder uses variable-length encoding to represent these values efficiently.

Classes:
    ParticleEncoder: Domain-tuned encoder for particle physics collision event data.
"""

class ParticleEncoder:
    """
    Domain-tuned encoder for particle physics collision event data.

    Attributes:
        _charge_bits (int): Number of bits to use for charge representation.
        _energy_bits (int): Number of bits to use for energy representation.
    """

    def __init__(self, charge_bits=8, energy_bits=16):
        """
        Initialize the encoder with specified bit widths.

        Args:
            charge_bits (int, optional): Number of bits to use for charge representation. Defaults to 8.
            energy_bits (int, optional): Number of bits to use for energy representation. Defaults to 16.
        """
        self._charge_bits = charge_bits
        self._energy_bits = energy_bits

    def encode_charge(self, charge):
        """
        Encode a particle's charge using variable-length encoding.

        Args:
            charge (int): Charge value to encode.

        Returns:
            int: Encoded charge value.
        """
        if abs(charge) <= 2**self._charge_bits - 1:
            # Use fixed-size encoding for small charges
            return charge & ((1 << self._charge_bits) - 1)
        else:
            # Use variable-length encoding for large charges
            sign = 1 if charge > 0 else -1
            magnitude = abs(charge)
            result = (sign << (self._charge_bits + 1)) | (magnitude & ((1 << self._charge_bits) - 1))
            return result

    def encode_energy(self, energy):
        """
        Encode a particle's energy using variable-length encoding.

        Args:
            energy (int): Energy value to encode.

        Returns:
            int: Encoded energy value.
        """
        if energy <= 2**self._energy_bits - 1:
            # Use fixed-size encoding for small energies
            return energy & ((1 << self._energy_bits) - 1)
        else:
            # Use variable-length encoding for large energies
            sign = 1 if energy > 0 else -1
            magnitude = abs(energy)
            result = (sign << (self._energy_bits + 1)) | (magnitude & ((1 << self._energy_bits) - 1))
            return result

    def encode_particle(self, charge, energy):
        """
        Encode a particle's properties using variable-length encoding.

        Args:
            charge (int): Charge value of the particle.
            energy (int): Energy value of the particle.

        Returns:
            int: Encoded particle properties.
        """
        return self.encode_charge(charge) | (self.encode_energy(energy) << self._charge_bits)
