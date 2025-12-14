# Solar Facility & Network Optimization

Starter repo implementing the facility + relay optimization pipeline described in the provided handoff.

Features
- Core geometry utilities (`dist`, `circle_intersections`, relay placement)
- Greedy set cover + redundancy pruning
- Lexicographic MST (min relays then wire length)
- Relay insertion on long segments
- Facility relocation step
- Minimal CLI to run on a CSV of demand points

Quickstart

1. Create a virtualenv and install (none required for core; Python 3.8+ recommended).

2. Run the example CLI (CSV format: `x,y` per line):

```bash
python -m solar_opt.cli example_data.csv
```

Repository layout
- `src/solar_opt/` - library modules
- `tests/` - basic unit tests
- `README.md` - this file

Notes
This is a lightweight starting point; add GIS import/export, cost models, or solver-backed set cover as needed.