# Contributing to Ableton Device Creator

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Development Setup

This project uses [uv](https://docs.astral.sh/uv/) for fast, reliable Python package management.

### Prerequisites

```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or with Homebrew
brew install uv
```

### Setup

```bash
# Clone the repository
git clone https://github.com/ben-juodvalkis/Ableton-Device-Creator.git
cd Ableton-Device-Creator

# Create virtual environment and install dependencies
uv sync --all-extras --dev

# Install pre-commit hooks
uv run pre-commit install --hook-type commit-msg --hook-type pre-commit
```

## Development Commands

Use the Makefile for common tasks:

```bash
make help          # Show all available commands
make dev           # Install with dev dependencies
make check         # Run all checks (lint + format + typecheck)
make test          # Run tests
make test-cov      # Run tests with coverage
make clean         # Remove cache files
make clean-all     # Remove cache + build + venv
make build         # Build package
```

Or run tools directly:

```bash
uv run ruff check src/    # Lint
uv run ruff format src/   # Format
uv run mypy src/          # Type check
uv run pytest             # Test
```

## Commit Message Convention

This project uses [Conventional Commits](https://www.conventionalcommits.org/) for automated versioning and changelog generation.

### Format

```
<type>(<scope>): <description>

[optional body]

[optional footer(s)]
```

### Types

| Type | Description | Version Bump |
|------|-------------|--------------|
| `feat` | New feature | Minor |
| `fix` | Bug fix | Patch |
| `docs` | Documentation only | None |
| `style` | Code style (formatting) | None |
| `refactor` | Code change that neither fixes nor adds | None |
| `perf` | Performance improvement | Patch |
| `test` | Adding/correcting tests | None |
| `build` | Build system or dependencies | None |
| `ci` | CI configuration | None |
| `chore` | Other changes | None |

### Scopes

- `core` - ADG encoder/decoder
- `drum-rack` - Drum rack creation/modification
- `sampler` - Sampler/Simpler creation
- `macro` - Macro mapping (colors, transpose)
- `cli` - Command-line interface
- `deps` - Dependencies

### Examples

```bash
# Feature
feat(drum-rack): add velocity layer support

# Bug fix
fix(core): handle empty XML elements in decoder

# Breaking change (add ! after type)
feat(sampler)!: change default layout to chromatic

BREAKING CHANGE: Default layout changed from 'drum' to 'chromatic'

# Documentation
docs: update API examples in README
```

### Using Commitizen

For guided commit message creation:

```bash
uv run cz commit
```

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feat/amazing-feature`)
3. Make your changes following the commit conventions
4. Run all checks: `uv run ruff check src/ && uv run mypy src/ && uv run pytest`
5. Test manually in Ableton Live
6. Push to your fork (`git push origin feat/amazing-feature`)
7. Open a Pull Request

## Code Quality Checklist

- [ ] Linting passes (`uv run ruff check src/`)
- [ ] Formatting is correct (`uv run ruff format --check src/`)
- [ ] Type hints added and mypy passes (`uv run mypy src/`)
- [ ] Tests pass (`uv run pytest`)
- [ ] Tested manually in Ableton Live
- [ ] No new core dependencies (stdlib only)
- [ ] Documentation updated if needed

## Release Process

Releases are automated via [Release Please](https://github.com/googleapis/release-please):

1. Conventional commits on `main` trigger Release Please
2. A PR is created with version bump and CHANGELOG update
3. Merging the PR creates a GitHub release
4. Package is automatically published to PyPI via trusted publishing

## Testing Philosophy

This project prioritizes **production-proven code** over extensive test coverage:

- **Primary validation**: Manual testing in Ableton Live
- **Immediate feedback**: Invalid ADG files fail to load in DAW
- **Focus**: Real-world usage over synthetic tests

## Project Structure

```
src/ableton_device_creator/
├── core/           # ADG encoder/decoder
├── drum_racks/     # Drum rack creation
├── sampler/        # Sampler/Simpler creation
├── macro_mapping/  # Colors, transpose
├── cli.py          # CLI interface
└── py.typed        # PEP 561 type marker

tests/              # Test files
templates/          # Device templates
```

## Questions?

- Open an [issue](https://github.com/ben-juodvalkis/Ableton-Device-Creator/issues)
- Check existing [discussions](https://github.com/ben-juodvalkis/Ableton-Device-Creator/discussions)
