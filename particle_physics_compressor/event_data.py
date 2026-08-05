"""
Module for representing a collision event data set.

This class provides methods to store and retrieve data related to a single collision event,
such as particles, their momenta, and energies. It is designed to be used in conjunction with
the `particle_physics_compressor.encoder` module.
"""

class CollisionEvent:
    """
    Represents a collision event data set.

    Attributes:
        particles (list): List of Particle objects associated with the event.
        timestamp (float): Timestamp of the event in nanoseconds since the Unix epoch.
        energy (float): Total energy released in the event in GeV.
    """

    def __init__(self):
        """
        Initializes a new CollisionEvent object.

        :param particles: List of Particle objects associated with the event.
        :type particles: list
        :param timestamp: Timestamp of the event in nanoseconds since the Unix epoch.
        :type timestamp: float
        :param energy: Total energy released in the event in GeV.
        :type energy: float
        """
        self.particles = []
        self.timestamp = 0.0
        self.energy = 0.0

    def add_particle(self, particle):
        """
        Adds a Particle object to the list of particles.

        :param particle: Particle object associated with the event.
        :type particle: Particle
        """
        self.particles.append(particle)

    @property
    def total_energy(self):
        """
        Gets the total energy released in the event in GeV.

        :return: Total energy released in the event in GeV.
        :rtype: float
        """
        return sum(p.energy for p in self.particles)
