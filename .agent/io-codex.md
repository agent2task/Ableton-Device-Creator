
• I reviewed the repo: it’s a device generator (no Live control, no
  audio analysis). The core is drum rack/sampler creation plus macro
  mapping via templates and filename-based sample categorization in
  src/ableton_device_creator/drum_racks/sample_utils.py, with a CLI in
  src/ableton_device_creator/cli.py and templates in templates/.

  Backward Plan (Goal → Prereqs)

  - G0 Goal: Ableton set with drum rack + bass track that A/B matches
    the reference’s drum/bass feel and arrangement.
  - G1 Validation ready: A/B checklist + similarity thresholds defined
    (tempo, groove, spectral balance, transient feel).
  - G2 Deliverables built: Drum rack .adg, bass patch/chain,
    arrangement skeleton (sections + bar markers).
  - G3 Specs locked: Drum rack spec (pad map, samples, macros,
    processing), bass spec (osc/filter/env/FX), arrangement map.
  - G4 Reference decoded: Tempo, key/root, section lengths, drum
    pattern archetypes, bass contour.
  - G5 Infrastructure: Planning workflow (Langflow/CrewAI/claude-cli)
    + device creation (this repo) + sample library organized to match
    categorization.

  Sequential Checklist (Pseudo‑code, Working Backwards)

  GOAL: High-similarity drum+bass tracks vs reference

  IF A/B similarity >= threshold:
      freeze rack + bass patch
      export reusable templates

  ELSE:
      verify arrangement_map exists
      verify drum_rack_spec exists
      verify bass_spec exists

      IF missing specs:
          build specs from reference_analysis
      IF missing reference_analysis:
          extract tempo/key/sections + drum/bass traits

      FOR drum_rack_spec:
          ensure samples match categorization rules
          create rack via ableton-device-creator template
          add macro mappings + post-processing chain

      FOR bass_spec:
          build bass patch + FX chain
          align sidechain + mono/low-end handling

      load into Live
      A/B test + take notes → update specs

  Planning Workflow (Langflow + CrewAI + claude-cli)

  - Planner agent: Turn reference notes into PlanSpec (arrangement +
    sound goals).
  - Kit designer agent: Produce DrumRackSpec (pad map, sample list,
    macro controls, FX).
  - Bass designer agent: Produce BassSpec (synth params, FX chain,
    MIDI pattern).
  - Executor agent: Call ableton_device_creator to build .adg from
    spec.
  - Critic agent: Compare A/B notes and update specs.

  PlanSpec Skeleton (for standardization)

  reference:
    title: "As The Rush Comes (i_o live edit)"
    bpm: 128
    key: "Amin"
    sections:
      - intro: bars 1-17
      - drop1: bars 17-49
      - break: bars 49-81
      - drop2: bars 81-113
  drums:
    rack_template: "templates/input_rack.adg"
    layout: "808"
    samples:
      kick: ["Kick_Deep_01.wav", ...]
      snare: ["Snare_Clap_02.wav", ...]
      hat: ["Hat_Closed_01.wav", ...]
    macros:
      1: "Kick Drive"
      2: "Hat Tightness"
    fx_chain:
      - drum_buss
      - saturator
      - glue_compressor
  bass:
    patch: "Wavetable Reese"
    fx_chain:
      - saturator
      - sidechain_comp
      - eq8
  validation:
    a_b_checks:
      - low_end weight vs reference
      - transient snap vs reference

  Infra Choice + Packages (PoC)

  - Recommended for PoC: Keep this repo as the “device builder,”
    create a separate uv 3.12 project for planning/orchestration.
      - Minimal: ableton-device-creator, pydantic, mido
      - Optional (analysis): librosa, basic-pitch
      - Optional (Live control): AbletonOSC + pylive + python-osc
  - FastMCP? Only if you need LLM-controlled tool calls inside Live.
    For the PoC, skip it and call the CLI or Python API directly.

  Key Repo Constraints That Shape the Plan

  - Sample categorization is filename-driven; align sample naming or
    use categorized folders to leverage it.
  - The repo doesn’t control Ableton Live, so Live automation is
    either manual or via OSC/Max.

  Questions to lock the plan

  - What sample library are you using, and can you standardize naming
    to match the repo’s categorization?
  - Do you want Live control automated (OSC/Max) or manual loading for
    the PoC?
  - Which Ableton Live version and OS are you on?

  Next steps (pick one)

  1. I draft a concrete PlanSpec for this exact track (with
     placeholders for your samples).
  2. I outline a minimal uv project scaffold + dependency list and CLI
     workflow.
  3. I map a first-pass drum rack spec using the repo’s templates and
     categorization rules.
