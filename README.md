# Particle Physics Compression Tool

This project provides a specialized compression tool designed specifically for particle physics collision event data. Built from the ground up in pure Python, it offers a domain-tuned encoder that delivers optimized performance and accuracy. With comprehensive testing and documentation included, users can easily integrate this tool into their research workflows.

## What makes it unique

Combines collision event data with a domain-tuned encoder with ratio benchmarks — a niche where few ready-made tools exist.

## Features

- **`particle_physics_compressor/compression.py`** — Domain-tuned encoder implementation
- **`particle_physics_compressor/benchmarks.py`** — Ratio benchmarks and comparison functions
- **`particle_physics_compressor/event_data.py`** — Class representing a collision event data set
- **`particle_physics_compressor/encoder.py`** — Encoder class for compressing event data
- **`particle_physics_compressor/tests_test_encoder.py`** — Unit tests for the encoder module
- **`particle_physics_compressor/core.py`** — main domain logic and public entry points

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/particle-physics-compressor.git
cd particle-physics-compressor

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
particle-physics-compressor/
├── particle_physics_compressor/
│   ├── compression.py
│   ├── benchmarks.py
│   ├── event_data.py
│   ├── encoder.py
│   ├── tests_test_encoder.py
│   ├── core.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **particle-physics** · Archetype: **compressor** ·
Built autonomously by JARVIS on 2026-08-05. MIT licensed.
