# Working-Backwards Workflow for Drum/Bass Recreation

This workflow follows TTD (validation-first). Start by defining how similarity will be judged, then back-fill specs, analysis, and device creation.

## 1) Validation First
- File: `plans/i-am-machine/validation.md`
- Define measurable thresholds for drums and bass.
- Use the checklist for every A/B pass.

## 2) PlanSpec
- File: `plans/i-am-machine/plan.yaml`
- Capture BPM, key, stems paths, section map, and sound targets.

## 3) Stem Analysis
- Script: `scripts/analyze_stems.py`
- Output: `plans/i-am-machine/analysis.json`
- Run:
  - `uv run python scripts/analyze_stems.py`

## 4) Specs
- Drum rack spec: `plans/i-am-machine/drum_rack_spec.yaml`
- Bass spec: `plans/i-am-machine/bass_spec.yaml`
- Update with real sample paths and synth settings.

## 5) Build Devices
- Drum rack: use `DrumRackCreator` and `templates/input_rack.adg`
- Bass: build patch in Live from the BassSpec

## 6) A/B Loop
- Use the validation checklist
- Log iterations in `plans/i-am-machine/iterations.md`

## Task Master Commands
- `task-master list`
- `task-master show <id>`
- `task-master set-status --id=<id> --status=in-progress|done`
