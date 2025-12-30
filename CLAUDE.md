# CLAUDE.md

Guidance for Claude Code when working with this repository.

## Project Overview

**Ableton Device Creator V3.0** - Python library for creating/modifying Ableton Live devices (.adg/.adv) from audio samples.

- **Python:** 3.10+
- **Dependencies:** Zero (core), Click (CLI optional)
- **Build:** uv + hatchling

## Architecture

```
src/ableton_device_creator/
├── core/           # ADG encoder/decoder (gzip XML)
├── drum_racks/     # Drum rack creation/modification
├── sampler/        # Sampler/Simpler creation
├── macro_mapping/  # Color coding, transpose
├── cli.py          # Click CLI
└── py.typed        # PEP 561 marker
```

## Key Technical Info

### ADG/ADV Format
- Gzipped XML files (mtime=0, no filename header)
- Workflow: decompress → modify XML → recompress

### Development Commands

```bash
make dev        # Install with dev dependencies
make check      # Run lint + format checks
make test       # Run tests
make clean-all  # Remove all caches
uv run adc --help  # CLI
```

### Running Code

```bash
# Python API
from ableton_device_creator.drum_racks import DrumRackCreator
creator = DrumRackCreator(template="templates/input_rack.adg")
creator.from_folder("samples/", output="MyKit.adg")

# CLI
adc drum-rack create samples/ -o MyKit.adg
```

## Modules

| Module | Purpose |
|--------|---------|
| `core/` | decode_adg/encode_adg - gzip XML handling |
| `drum_racks/` | DrumRackCreator, DrumRackModifier |
| `sampler/` | SamplerCreator (chromatic/drum layouts), SimplerCreator |
| `macro_mapping/` | DrumPadColorMapper, TransposeMapper |

## Sample Categorization

Keywords detected in filenames:
- **Kicks:** kick, bd, bassdrum, kck
- **Snares:** snare, sd, snr
- **Hats:** hat, hh, hihat
- **Claps:** clap, cp
- **Perc:** perc, shaker, conga

## Common Issues

| Issue | Solution |
|-------|----------|
| Template not found | Use absolute path or check templates/ |
| No samples found | Check audio files exist, use --recursive |
| Device won't load | Roundtrip test: decode → encode → decode |
| Click not installed | `uv sync --all-extras` or use Python API |

## References

- [README.md](README.md) - Full documentation
- [CONTRIBUTING.md](CONTRIBUTING.md) - Development guide, commit conventions
- [CHANGELOG.md](CHANGELOG.md) - Version history
- [docs/CLI_GUIDE.md](docs/CLI_GUIDE.md) - CLI reference
