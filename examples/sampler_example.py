#!/usr/bin/env python3
"""Sampler and Simpler device creation examples."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from ableton_device_creator.sampler import SamplerCreator, SimplerCreator


def find_samples(min_count: int = 5) -> tuple[Path | None, list[Path]]:
    """Find a folder with audio samples."""
    locations = [
        Path.home() / "Music/Native Instruments",
        Path("/Library/Application Support/Native Instruments"),
        Path.home() / "Documents/Ableton/User Library/Samples",
        Path.home() / "Music",
    ]
    for base in locations:
        if not base.exists():
            continue
        for folder in base.rglob("*"):
            if folder.is_dir():
                wav_files = list(folder.glob("*.wav"))[:10]
                if len(wav_files) >= min_count:
                    return folder, wav_files
    return None, []


def example_chromatic_sampler(samples: list[Path], template: Path, output_dir: Path):
    """Create a chromatic sampler instrument."""
    print("Creating Chromatic Sampler")
    print("-" * 40)

    creator = SamplerCreator(template=template)
    output = output_dir / "chromatic_sampler.adg"
    result = creator.from_samples_list(samples=samples[:10], output=output, layout="chromatic")

    print(f"Created: {result}")
    print(f"Mapped {min(10, len(samples))} samples chromatically from C-2 upward")
    print()


def example_simpler_devices(samples: list[Path], template: Path, output_dir: Path):
    """Create individual Simpler devices."""
    print("Creating Simpler Devices")
    print("-" * 40)

    creator = SimplerCreator(template=template)
    output_folder = output_dir / "simplers"
    output_folder.mkdir(exist_ok=True)

    created = []
    for sample in samples[:3]:
        output_adv = output_folder / f"{sample.stem}.adv"
        result = creator.from_sample(sample, output_adv)
        created.append(result)

    print(f"Created {len(created)} Simpler devices:")
    for adv in created:
        print(f"  - {adv.name}")

    info = creator.get_sample_info(created[0])
    print(f"\nSample info for {created[0].name}:")
    print(f"  Name: {info.get('name', 'N/A')}")
    print(f"  Sample Rate: {info.get('sample_rate', 'N/A')} Hz")
    print()


def main():
    print("=" * 50)
    print("Ableton Device Creator - Sampler Examples")
    print("=" * 50)
    print()

    sample_folder, samples = find_samples()
    if not samples:
        print("No samples found. Check these locations:")
        print("  - ~/Music/Native Instruments/")
        print("  - ~/Documents/Ableton/User Library/Samples/")
        return

    print(f"Found samples: {sample_folder}")
    print(f"Sample count: {len(samples)}")
    print()

    base = Path(__file__).parent.parent
    sampler_template = base / "templates/sampler-rack.adg"
    simpler_template = base / "templates/simpler-template.adv"
    output_dir = base / "output"
    output_dir.mkdir(exist_ok=True)

    if not sampler_template.exists():
        print(f"Template not found: {sampler_template}")
        return

    example_chromatic_sampler(samples, sampler_template, output_dir)

    if simpler_template.exists():
        example_simpler_devices(samples, simpler_template, output_dir)

    print("=" * 50)
    print("Open the output/ files in Ableton Live to test!")
    print("=" * 50)


if __name__ == "__main__":
    main()
