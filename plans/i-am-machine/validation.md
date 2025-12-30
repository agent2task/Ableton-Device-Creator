# Validation Checklist - I Am Machine (136 BPM, F minor)

## Setup
- Level match drum stem and recreated drums within 0.5 dB RMS (or -14 LUFS short-term).
- Level match bass stem and recreated bass within 0.5 dB RMS.
- Disable master limiting; compare at the same monitoring level.

## Drum similarity thresholds
- Low-end energy (20-80 Hz) within +/-1.5 dB of the drum stem.
- Kick fundamental peak within +/-3 Hz of the reference peak.
- Transient density (onsets per bar) within +/-10%.
- Hat brightness (6-12 kHz spectral centroid) within +/-10%.
- Groove timing: average hat offset within +/-10 ms.

## Bass similarity thresholds
- Bass fundamental peak within +/-3 Hz of the reference peak.
- Low-mid balance (80-250 Hz) within +/-1.5 dB.
- Envelope decay time within +/-20 ms.
- Sidechain depth within +/-2 dB.

## Pass criteria
- Drums: at least 4 of 5 thresholds pass.
- Bass: at least 3 of 4 thresholds pass.
- Subjective A/B: "close enough to mix interchange" on two passes.

## Notes
- Use `scripts/analyze_stems.py` for quantitative metrics.
- Log changes in `plans/i-am-machine/iterations.md`.
