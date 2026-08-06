"""Demo for Particle Physics Compression Tool."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import particle_physics_compressor

print("Particle Physics Compression Tool", "v" + particle_physics_compressor.__version__)
print("modules:", [m for m in dir(particle_physics_compressor) if not m.startswith('_')])
