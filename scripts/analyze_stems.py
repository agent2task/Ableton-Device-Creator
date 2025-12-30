#!/usr/bin/env python3
"""Analyze drum and bass stems with basic spectral and transient metrics."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import librosa
import numpy as np

DEFAULT_DRUMS = (
    "stems/lilly-palmer/i-am-machine/" "1230-i-am-machine-mp3 DRUMS STEM - I AM MACHINE.mp3"
)
DEFAULT_BASS = (
    "stems/lilly-palmer/i-am-machine/" "1230-i-am-machine-mp3 BASS STEM - I AM MACHINE.mp3"
)
DEFAULT_OUT = "plans/i-am-machine/analysis.json"


def _band_energy_db(spectrum: np.ndarray, freqs: np.ndarray, low: float, high: float) -> float:
    mask = (freqs >= low) & (freqs <= high)
    if not np.any(mask):
        return float("nan")
    band = spectrum[mask].mean(axis=0)
    return float(librosa.amplitude_to_db(np.mean(band), ref=1.0))


def _peak_freq(freqs: np.ndarray, spectrum: np.ndarray, low: float, high: float) -> float:
    mask = (freqs >= low) & (freqs <= high)
    if not np.any(mask):
        return float("nan")
    band = spectrum[mask].mean(axis=1)
    return float(freqs[mask][np.argmax(band)])


def analyze_stem(path: Path, sr: int = 44100) -> dict[str, float | str]:
    y, sr = librosa.load(path, sr=sr, mono=True)
    duration = float(len(y) / sr)

    rms = librosa.feature.rms(y=y)[0]
    rms_db = librosa.amplitude_to_db(rms, ref=1.0)

    centroid = librosa.feature.spectral_centroid(y=y, sr=sr)[0]
    rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr, roll_percent=0.85)[0]

    onset_env = librosa.onset.onset_strength(y=y, sr=sr)
    onsets = librosa.onset.onset_detect(onset_envelope=onset_env, sr=sr, units="time")
    onset_rate = float(len(onsets) / duration) if duration > 0 else 0.0

    stft = np.abs(librosa.stft(y))
    freqs = librosa.fft_frequencies(sr=sr)

    return {
        "path": str(path),
        "duration_sec": duration,
        "rms_db_mean": float(np.mean(rms_db)),
        "rms_db_p95": float(np.percentile(rms_db, 95)),
        "spectral_centroid_hz_mean": float(np.mean(centroid)),
        "spectral_rolloff_hz_mean": float(np.mean(rolloff)),
        "onset_rate_per_sec": onset_rate,
        "low_end_db_20_80": _band_energy_db(stft, freqs, 20, 80),
        "low_mid_db_80_250": _band_energy_db(stft, freqs, 80, 250),
        "peak_freq_20_200": _peak_freq(freqs, stft, 20, 200),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze drum and bass stems.")
    parser.add_argument("--drums", default=DEFAULT_DRUMS, help="Path to drums stem")
    parser.add_argument("--bass", default=DEFAULT_BASS, help="Path to bass stem")
    parser.add_argument("--out", default=DEFAULT_OUT, help="Output JSON path")
    parser.add_argument("--sr", type=int, default=44100, help="Sample rate")
    args = parser.parse_args()

    drums_path = Path(args.drums)
    bass_path = Path(args.bass)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    result = {
        "drums": analyze_stem(drums_path, sr=args.sr),
        "bass": analyze_stem(bass_path, sr=args.sr),
    }

    out_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote analysis to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
