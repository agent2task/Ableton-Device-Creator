# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [3.0.0-alpha.1] - 2025-11-29

### Added

- **Modern Python Package** - Installable via pip with proper module structure
- **CLI Tool** (`adc`) - Command-line interface with Click for quick workflows
  - `adc drum-rack create|color|remap` - Drum rack commands
  - `adc sampler create` - Sampler creation
  - `adc simpler create` - Simpler device creation
  - `adc util decode|encode|info` - Utility commands
- **DrumRackCreator** - Create drum racks from sample folders
  - Sequential pad filling with `from_folder()`
  - Category-based organization with `from_categorized_folders()`
  - Multiple layouts: standard, 808, percussion
- **DrumRackModifier** - Modify existing drum racks
  - MIDI note remapping with `remap_notes()`
  - Note mapping extraction with `get_note_mappings()`
- **SamplerCreator** - Multi-Sampler instrument creation
  - Chromatic layout (C-2 upward)
  - Drum layout (8 kicks, 8 snares, 8 hats, 8 perc)
  - Percussion layout (from C1)
- **SimplerCreator** - Individual Simpler device creation
  - Batch mode (one .adv per sample)
  - Single sample mode
- **DrumPadColorMapper** - Auto-color drum pads by sample type
- **TransposeMapper** - Add transpose macro controls
- **Sample Categorization** - Auto-detect sample types by filename
  - Kicks, snares, hats, claps, toms, cymbals, percussion
- **Core Utilities**
  - `decode_adg()` - Decompress ADG/ADV to XML
  - `encode_adg()` - Compress XML to ADG/ADV
- **Templates** - Empty device templates for creation
  - `input_rack.adg` - 32-pad drum rack
  - `sampler-rack.adg` - Multi-Sampler
  - `simpler-template.adv` - Simpler

### Changed

- Complete rewrite from 111 scripts to 15 organized Python classes
- New import paths (`from ableton_device_creator.drum_racks import ...`)
- Class-based API instead of standalone scripts

### Deprecated

- V2 scripts moved to `archive-v2-scripts/` (111 scripts preserved)
- V1 code archived in `archive-v1/`

### Fixed

- PR review issues and documentation cleanup

## [2.0.0] - 2025-11-28

### Added

- Production-ready scripts from live performance system
- 111 production scripts for various Ableton device operations
- Production drum rack templates from Looping project
- Omnisphere pipeline and comprehensive tests
- Migration of 82 production scripts from Looping repo

### Changed

- Organized scripts into categorized folders
- Post-migration cleanup and documentation
- V1 scripts archived before V2 migration

### Removed

- Omnisphere tools (migrated to separate repository)
- Obsolete modules and deprecated scripts

## [1.x] - Early 2025

### Added

- Initial drum rack creation scripts
- Basic ADG file encoding/decoding
- Sample swap functionality
- Multi-pad operations
- Batch pitch shift utilities
- ALS (Ableton Live Set) analysis tools
- Battery factory kits support
- Percussion kit creation
- Simpler device creation
- Sampler XML generation with dynamic key range mapping
- Macro value modification scripts

### Changed

- Enhanced sampler sample organization
- Improved rack name generation
- Refactored time signature extraction logic

### Fixed

- Various script updates and reorganizations
- Code cleanup and maintainability improvements

---

## Summary of Project Evolution

### V3.0 (November 2025) - Modern Python Package
Complete rewrite as a professional Python library:
- 111 scripts consolidated into 15 classes
- Zero core dependencies (Click optional for CLI)
- pip-installable package
- Comprehensive documentation

### V2.0 (November 2024-2025) - Production Scripts
Battle-tested scripts from live performance:
- 82 scripts migrated from production systems
- 2+ years of real-world usage
- Focus on reliability and stability

### V1.0 (February-May 2025) - Proof of Concept
Initial development and experimentation:
- Core ADG/ADV file format understanding
- Basic drum rack and sampler creation
- ALS file analysis tools

[Unreleased]: https://github.com/ben-juodvalkis/Ableton-Device-Creator/compare/v3.0.0-alpha.1...HEAD
[3.0.0-alpha.1]: https://github.com/ben-juodvalkis/Ableton-Device-Creator/compare/v2.0.0...v3.0.0-alpha.1
[2.0.0]: https://github.com/ben-juodvalkis/Ableton-Device-Creator/compare/v1.0.0...v2.0.0
