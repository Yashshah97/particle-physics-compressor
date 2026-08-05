"""
Particle Physics Compression Tool - Encoder module.

This module contains the encoder class responsible for compressing collision event data.
"""

class Encoder:
    """
    Encoder class for compressing event data.

    Attributes:
        threshold (int): The minimum number of particles required to trigger compression.

    Methods:
        encode(data): Compresses the given event data.
        decompress(compressed_data): Decompresses the given compressed data.
    """

    def __init__(self, threshold=100):
        """
        Initializes the Encoder instance with a specified threshold.

        Args:
            threshold (int): The minimum number of particles required to trigger compression. Defaults to 100.
        """
        self.threshold = threshold

    def encode(self, data):
        """
        Compresses the given event data by grouping particles.

        Args:
            data (list[tuple]): A list of particle coordinates.

        Returns:
            tuple: The compressed data and a dictionary mapping original indices to new indices.
        """
        if len(data) < self.threshold:
            return data, {}

        # Simple example compression: group particles by their x-coordinate
        compressed_data = {}
        index_map = {}
        for i, (x, y, z) in enumerate(data):
            key = int(x)
            if key not in compressed_data:
                compressed_data[key] = []
            compressed_data[key].append((y, z))
            index_map[i] = len(compressed_data[key]) - 1

        return list(compressed_data.values()), index_map

    def decompress(self, compressed_data):
        """
        Decompresses the given compressed data.

        Args:
            compressed_data (list[tuple]): A list of particle coordinates grouped by their x-coordinate.

        Returns:
            list[tuple]: The decompressed event data.
        """
        return [(x, y, z) for key in compressed_data for i, (y, z) in enumerate(key)]
