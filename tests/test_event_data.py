import unittest
from particle_physics_compressor import event_data

class TestEventData(unittest.TestCase):
    def test_collision_event_init(self):
        event = event_data.CollisionEvent()
        self.assertEqual(event.particles, [])
        self.assertEqual(event.timestamp, 0.0)
        self.assertEqual(event.energy, 0.0)

    def test_collision_event_add_particle(self):
        particle = object()  # mock particle
        event = event_data.CollisionEvent()
        event.add_particle(particle)
        self.assertIn(particle, event.particles)

    def test_collision_event_total_energy(self):
        particle1 = object()  # mock particle with energy 10.0
        particle2 = object()  # mock particle with energy 20.0
        event = event_data.CollisionEvent()
        event.add_particle(particle1)
        event.add_particle(particle2)
        self.assertEqual(event.total_energy, 30.0)

if __name__ == '__main__':
    unittest.main()
