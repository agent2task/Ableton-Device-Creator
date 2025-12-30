# i_o Production Pipeline - Working Backwards

**Reference Track:** i_o x Motorcycle - As The Rush Comes (i_o live edit)
**Goal:** High similarity local drum + bass tracks matching reference arrangement
**Approach:** Plan-first methodology inspired by Cursor/Claude/Antigravity implementation plans

---

## PHASE 0: INFRASTRUCTURE SETUP (Planning Layer)

### 0.1 Decision: Fresh FastMCP Project vs. Existing Ableton-MCP
```pseudocode
IF ableton-mcp is unstable THEN
  CREATE fresh_project WITH
    - Python 3.12 (uv project)
    - FastMCP framework
    - Focused scope: proof-of-concept
    - Packages: basic-pitch, librosa, pedalboard, signalflow
  ELSE
    FIX existing ableton-mcp
END IF

REASON: Clean slate allows rapid prototyping without legacy bugs
```

### 0.2 Planning Infrastructure Stack
```pseudocode
LAYER 1: Orchestration
  - Langflow 1.7+ (visual flow builder)
  - CrewAI (agent coordination)
  - claude-cli (plan generation)

LAYER 2: Audio Analysis
  - librosa (feature extraction)
  - basic-pitch (MIDI transcription)
  - pedalboard (audio effects)

LAYER 3: Ableton Control
  - FastMCP (Model Context Protocol server)
  - AbletonOSC + pylive (Live control)
  - signalflow (DSP prototyping)

LAYER 4: State Management
  - SQLite (pattern/preset database)
  - LanceDB (embedding similarity search)
  - Textual TUI (monitoring interface)
```

### 0.3 Create Planning Agents (CrewAI)
```pseudocode
AGENT: Audio Analyst
  ROLE: Analyze reference track structure
  TOOLS: [librosa, basic-pitch, spectral_analyzer]
  OUTPUT: frequency_profile, rhythm_grid, arrangement_map

AGENT: Sound Designer
  ROLE: Match i_o sonic signature
  TOOLS: [pedalboard, signalflow, synth_presets]
  OUTPUT: drum_rack_spec, bass_synth_spec, effects_chain

AGENT: Arrangement Architect
  ROLE: Recreate track structure
  TOOLS: [ableton_live_api, midi_sequencer]
  OUTPUT: timeline_blueprint, automation_curves

AGENT: Quality Controller
  ROLE: Compare output to reference
  TOOLS: [similarity_metrics, spectral_diff]
  OUTPUT: deviation_report, improvement_suggestions
```

---

## PHASE 1: REFERENCE ANALYSIS (Working Backwards from Target)

### 1.1 Extract Reference Audio
```pseudocode
INPUT: https://www.youtube.com/watch?v=9GOLJJrAeb4

STEP 1: Download audio
  yt_dlp.download(
    url="https://www.youtube.com/watch?v=9GOLJJrAeb4",
    format="bestaudio",
    output="references/io_as_rush_comes.wav"
  )

STEP 2: Normalize and prepare
  audio = librosa.load("references/io_as_rush_comes.wav", sr=44100)
  audio_normalized = librosa.util.normalize(audio)

OUTPUT: references/io_as_rush_comes.wav (44.1kHz, 16-bit)
```

### 1.2 Separate Stems
```pseudocode
TOOL: Demucs or Spleeter

stems = audio_separator.separate(
  audio="references/io_as_rush_comes.wav",
  separation_type="5stem",  # drums, bass, vocals, other, piano
  output_dir="references/stems/"
)

OUTPUT:
  - drums.wav
  - bass.wav
  - other.wav  # for context
```

### 1.3 Analyze Drum Characteristics
```pseudocode
ANALYZE: drums.wav

STEP 1: Onset detection
  onset_frames = librosa.onset.onset_detect(
    y=drums_audio,
    sr=44100,
    units="frames"
  )

STEP 2: Transient extraction
  kick_hits = extract_transients(drums_audio, freq_range=[20, 100])
  snare_hits = extract_transients(drums_audio, freq_range=[150, 300])
  hihat_hits = extract_transients(drums_audio, freq_range=[6000, 12000])

STEP 3: Spectral fingerprint
  FOR EACH hit_type IN [kick, snare, hihat, perc]:
    spectral_centroid[hit_type] = librosa.feature.spectral_centroid(hit_audio)
    spectral_rolloff[hit_type] = librosa.feature.spectral_rolloff(hit_audio)
    mfcc[hit_type] = librosa.feature.mfcc(hit_audio, n_mfcc=13)

OUTPUT: JSON profile
{
  "kick": {
    "fundamental_freq": 55.0,
    "attack_ms": 2.3,
    "decay_ms": 180.0,
    "spectral_centroid": 85.2,
    "compression_ratio": 4.1,
    "saturation_drive": 0.3
  },
  "snare": {...},
  "hihat": {...},
  "perc": {...}
}
```

### 1.4 Analyze Bass Characteristics
```pseudocode
ANALYZE: bass.wav

STEP 1: Fundamental frequency tracking
  f0 = librosa.yin(bass_audio, fmin=20, fmax=400)
  note_sequence = basic_pitch.transcribe(bass_audio)

STEP 2: Envelope analysis
  attack_time = calculate_attack(bass_audio)
  sustain_level = calculate_sustain(bass_audio)
  release_time = calculate_release(bass_audio)

STEP 3: Harmonic content
  harmonic_series = librosa.harmonic(bass_audio)
  sub_bass_content = measure_energy(bass_audio, freq_range=[20, 60])
  mid_bass_content = measure_energy(bass_audio, freq_range=[60, 200])

STEP 4: Effects detection
  sidechain_depth = detect_sidechain_compression(bass_audio, kick_hits)
  filter_modulation = detect_filter_sweep(bass_audio)
  distortion_amount = detect_saturation(bass_audio)

OUTPUT: JSON profile
{
  "bass": {
    "synth_type": "analog_subtractive",
    "osc_waveforms": ["sawtooth", "square"],
    "filter_cutoff_range": [200, 2500],
    "filter_resonance": 0.6,
    "sidechain": {
      "ratio": 8.1,
      "attack": 1.0,
      "release": 150.0
    },
    "fx_chain": ["saturator", "eq", "compressor", "utility"]
  }
}
```

### 1.5 Arrangement Mapping
```pseudocode
ANALYZE: Full mix for structure

STEP 1: Beat detection
  tempo = librosa.beat.tempo(audio)[0]
  beat_frames = librosa.beat.beat_track(audio, sr=44100)

STEP 2: Section detection
  sections = madmom.features.downbeats.DBNDownBeatTracker()(audio)
  # Typical i_o structure: Intro → Build → Drop → Breakdown → Build → Drop → Outro

STEP 3: Energy analysis
  FOR EACH bar IN track:
    rms_energy[bar] = librosa.feature.rms(audio[bar_start:bar_end])
    spectral_flux[bar] = calculate_spectral_flux(audio[bar_start:bar_end])

OUTPUT: Arrangement timeline
{
  "tempo_bpm": 128.0,
  "key": "A minor",
  "sections": [
    {"name": "intro", "bars": [1, 16], "energy": 0.3},
    {"name": "build_1", "bars": [17, 32], "energy": 0.6},
    {"name": "drop_1", "bars": [33, 64], "energy": 0.9},
    {"name": "breakdown", "bars": [65, 80], "energy": 0.4},
    {"name": "build_2", "bars": [81, 96], "energy": 0.7},
    {"name": "drop_2", "bars": [97, 128], "energy": 1.0}
  ],
  "drum_patterns": {
    "intro": "minimal_kick_hat",
    "build_1": "kick_snare_hat_progressive",
    "drop_1": "full_pattern_variation_A",
    "breakdown": "perc_only",
    "build_2": "kick_snare_hat_progressive",
    "drop_2": "full_pattern_variation_B"
  }
}
```

---

## PHASE 2: SOUND DESIGN PLANNING

### 2.1 Drum Sound Selection Strategy
```pseudocode
STRATEGY: i_o-style techno drums
  - Deep, punchy kicks (sub-heavy, tight transient)
  - Crisp, layered snares (body + top)
  - Rolling hi-hats (16th note rhythms)
  - Industrial percussion (metallic, distorted)

SAMPLE SOURCING:
  IF building_from_scratch THEN
    USE signalflow TO
      1. Synthesize kick (sine → pitch envelope)
      2. Synthesize snare (noise + sine body)
      3. Synthesize hihat (noise → filter → envelope)
  ELSE
    CURATE samples FROM
      - Vengeance Essential Club Sounds
      - Samples From Mars
      - Custom recordings
  END IF

PROCESSING CHAIN (per sound):
  kick:
    - EQ (boost @ 60Hz, cut @ 300Hz)
    - Compression (ratio=4:1, fast attack)
    - Saturation (subtle warmth)
    - Transient shaper (enhance attack)

  snare:
    - Layer: [body, top, click]
    - EQ (boost @ 200Hz and 4kHz)
    - Compression (parallel)
    - Reverb (short plate, 0.8s)

  hihat:
    - EQ (HPF @ 8kHz)
    - Compression (gentle, 2:1)
    - Noise gate (tight)
```

### 2.2 Drum Rack Architecture
```pseudocode
RACK: io_inspired_drums.adg

STRUCTURE:
  Pad C1 (36): Kick
    - Sample: kick_sub_heavy.wav
    - Chain: [EQ Eight, Compressor, Saturator, Utility]
    - Macro 1: Punch (attack/sustain)
    - Macro 2: Sub Level (EQ band)

  Pad D1 (38): Snare
    - Sample Layer 1: snare_body.wav
    - Sample Layer 2: snare_top.wav
    - Chain: [Drum Buss, Reverb, EQ Eight]
    - Macro 3: Snap (transient shaper)
    - Macro 4: Room (reverb mix)

  Pad F#1 (42): Closed Hat
    - Sample: hihat_closed_tight.wav
    - Chain: [EQ Eight, Compressor, Auto Filter]
    - Macro 5: Brightness (filter cutoff)

  Pad A#1 (46): Open Hat
    - Sample: hihat_open_sizzle.wav
    - Chain: [EQ Eight, Gate, Reverb]
    - Macro 6: Decay (gate release)

  Pads C2-B2: Percussion
    - Various industrial/metallic samples
    - Chain: [Saturator, Delay, Reverb]
    - Macro 7: Dirt (saturation drive)
    - Macro 8: Space (delay/reverb mix)

POST-PROCESSING (Drum Bus):
  1. Glue Compressor (ratio=2:1, slow attack, auto release)
  2. EQ Eight (boost @ 80Hz, dip @ 400Hz, boost @ 10kHz)
  3. Saturator (Warm Tube preset, 10% drive)
  4. Limiter (ceiling=-0.3dB)
```

### 2.3 Bass Sound Design Strategy
```pseudocode
STRATEGY: i_o rolling bassline
  - Character: Dark, modulated, hypnotic
  - Synth: Analog-style subtractive
  - Pattern: Driving 16th notes, minimal melody
  - Effects: Heavy sidechain, filter automation

SYNTH PARAMETERS (Ableton Wavetable or Analog):
  osc_1:
    - Waveform: Sawtooth
    - Octave: -1
    - Level: 100%

  osc_2:
    - Waveform: Square
    - Octave: 0
    - Detune: +7 cents
    - Level: 40%

  filter:
    - Type: Low-pass 24dB
    - Cutoff: 400Hz (modulated)
    - Resonance: 0.65
    - Envelope Amount: +30%

  filter_envelope:
    - Attack: 5ms
    - Decay: 200ms
    - Sustain: 0%
    - Release: 50ms

  amp_envelope:
    - Attack: 1ms
    - Decay: infinite
    - Sustain: 100%
    - Release: 10ms

EFFECTS CHAIN:
  1. Sidechain Compressor (triggered by kick)
     - Ratio: 8:1
     - Attack: 1ms
     - Release: 150ms
     - Threshold: -30dB

  2. Saturator
     - Type: Analog Clip
     - Drive: 6dB

  3. EQ Eight
     - HPF @ 30Hz (clean sub)
     - Boost @ 80Hz (+3dB, Q=1.5)
     - Cut @ 500Hz (-2dB, Q=0.7)

  4. Compressor
     - Ratio: 3:1
     - Attack: 10ms
     - Release: auto

  5. Utility
     - Bass Mono (below 120Hz)
     - Width: 80%
```

---

## PHASE 3: IMPLEMENTATION (FastMCP + Ableton)

### 3.1 FastMCP Server Architecture
```pseudocode
PROJECT: io-production-assistant/

STRUCTURE:
  pyproject.toml
  src/
    io_assistant/
      __init__.py
      server.py          # FastMCP server
      audio_analysis.py  # Phase 1 functions
      sound_design.py    # Phase 2 functions
      ableton_control.py # Live API wrapper
      agents/
        analyst.py       # CrewAI Audio Analyst
        designer.py      # CrewAI Sound Designer
        arranger.py      # CrewAI Arrangement Architect
        qa.py           # CrewAI Quality Controller
  data/
    references/        # Reference audio
    profiles/          # JSON analysis outputs
    presets/          # Drum racks, synth presets
  flows/
    langflow/         # Langflow definitions

DEPENDENCIES (pyproject.toml):
  [project]
  name = "io-production-assistant"
  version = "0.1.0"
  requires-python = ">=3.12"
  dependencies = [
    "fastmcp>=0.3.0",
    "crewai>=0.80.0",
    "librosa>=0.10.0",
    "basic-pitch>=0.3.0",
    "pedalboard>=0.9.0",
    "pylive>=0.3.0",
    "signalflow>=0.4.0",
    "langflow>=1.7.0",
    "textual>=0.90.0",
    "mido>=1.3.0",
    "musicpy>=0.8.0"
  ]
```

### 3.2 FastMCP Tools Definition
```pseudocode
FILE: server.py

from fastmcp import FastMCP

mcp = FastMCP("io-production-assistant")

@mcp.tool()
def analyze_reference_track(audio_path: str) -> dict:
    """Extract drum, bass, and arrangement profiles from reference."""
    # Calls Phase 1.3, 1.4, 1.5
    return {
        "drum_profile": analyze_drums(audio_path),
        "bass_profile": analyze_bass(audio_path),
        "arrangement": map_arrangement(audio_path)
    }

@mcp.tool()
def design_drum_rack(profile: dict, output_path: str) -> str:
    """Create Ableton drum rack matching profile."""
    # Uses ableton_device_creator library
    from ableton_device_creator.drum_racks import DrumRackCreator

    creator = DrumRackCreator(template="templates/io_drum_template.adg")
    # Apply profile specifications
    creator.apply_profile(profile)
    creator.save(output_path)
    return f"Drum rack created: {output_path}"

@mcp.tool()
def design_bass_patch(profile: dict) -> dict:
    """Generate Wavetable preset matching bass profile."""
    # Creates Ableton Wavetable preset
    return create_wavetable_preset(profile)

@mcp.tool()
def create_arrangement(
    drum_rack_path: str,
    bass_preset_path: str,
    arrangement_map: dict
) -> str:
    """Create Ableton Live Set with arrangement."""
    # Uses AbletonOSC + pylive
    live = connect_to_ableton()

    # Create tracks
    live.create_midi_track("Drums")
    live.create_midi_track("Bass")

    # Load devices
    live.load_device(track=0, device_path=drum_rack_path)
    live.load_device(track=1, preset_path=bass_preset_path)

    # Program MIDI clips
    for section in arrangement_map["sections"]:
        create_drum_clip(track=0, section=section)
        create_bass_clip(track=1, section=section)

    return "Arrangement created in Ableton Live"

@mcp.tool()
def compare_to_reference(
    project_path: str,
    reference_path: str
) -> dict:
    """Quality check: compare output to reference."""
    # Exports bounced audio and compares
    bounce = export_audio(project_path)
    similarity = calculate_similarity(bounce, reference_path)

    return {
        "overall_similarity": similarity["score"],
        "drum_similarity": similarity["drums"],
        "bass_similarity": similarity["bass"],
        "suggestions": generate_improvement_suggestions(similarity)
    }
```

### 3.3 CrewAI Orchestration
```pseudocode
FILE: agents/__init__.py

from crewai import Agent, Task, Crew

# Define Agents
audio_analyst = Agent(
    role="Audio Analyst",
    goal="Extract technical profile from reference track",
    backstory="Expert in DSP and music production analysis",
    tools=[analyze_reference_track],
    llm="claude-3-7-sonnet"
)

sound_designer = Agent(
    role="Sound Designer",
    goal="Create drum and bass sounds matching profile",
    backstory="Ableton certified sound designer specializing in techno",
    tools=[design_drum_rack, design_bass_patch],
    llm="claude-3-7-sonnet"
)

arranger = Agent(
    role="Arrangement Architect",
    goal="Recreate track structure in Ableton",
    backstory="Professional music producer with 10+ years experience",
    tools=[create_arrangement],
    llm="claude-3-7-sonnet"
)

qa_specialist = Agent(
    role="Quality Controller",
    goal="Ensure output matches reference quality",
    backstory="Mastering engineer with critical ear",
    tools=[compare_to_reference],
    llm="claude-3-7-sonnet"
)

# Define Tasks
task_analyze = Task(
    description="Analyze i_o - As The Rush Comes for drum, bass, arrangement",
    agent=audio_analyst,
    expected_output="JSON profiles for drums, bass, arrangement"
)

task_design = Task(
    description="Design drum rack and bass patch from profiles",
    agent=sound_designer,
    expected_output="Drum rack .adg and bass preset files"
)

task_arrange = Task(
    description="Create arrangement in Ableton matching structure",
    agent=arranger,
    expected_output="Ableton Live Set with programmed clips"
)

task_qa = Task(
    description="Compare output to reference and suggest improvements",
    agent=qa_specialist,
    expected_output="Similarity report with actionable feedback"
)

# Create Crew
crew = Crew(
    agents=[audio_analyst, sound_designer, arranger, qa_specialist],
    tasks=[task_analyze, task_design, task_arrange, task_qa],
    process="sequential"
)

# Execute
result = crew.kickoff()
```

### 3.4 Langflow Integration
```pseudocode
FLOW: io-production-pipeline.json

NODES:
  1. Input Node
     - Type: File Upload
     - Accept: .wav, .mp3
     - Output: audio_path

  2. Reference Analysis
     - Type: Custom Component (FastMCP)
     - Tool: analyze_reference_track
     - Input: audio_path
     - Output: profiles

  3. Sound Design (Parallel)
     3a. Drum Rack Designer
         - Tool: design_drum_rack
         - Input: profiles.drum_profile
         - Output: drum_rack.adg

     3b. Bass Patch Designer
         - Tool: design_bass_patch
         - Input: profiles.bass_profile
         - Output: bass_preset.adv

  4. Arrangement Builder
     - Tool: create_arrangement
     - Inputs: drum_rack.adg, bass_preset.adv, profiles.arrangement
     - Output: live_set_path

  5. Quality Check
     - Tool: compare_to_reference
     - Inputs: live_set_path, audio_path
     - Output: similarity_report

  6. Iteration Decision
     - Type: Conditional
     - IF similarity_score < 0.85 THEN
         RETURN TO Node 3 WITH suggestions
       ELSE
         OUTPUT final_live_set
       END IF

VISUALIZATION:
  [Upload] → [Analyze] → [Design Drums] → [Arrange] → [QA] → [Output]
                      ↓   [Design Bass] ↗            ↓
                      └─────────────────────────────┘
                          (Iteration Loop)
```

---

## PHASE 4: PROOF OF CONCEPT EXECUTION

### 4.1 Minimal Viable Implementation
```pseudocode
GOAL: Single drum rack + bass track, 16-bar loop

SCOPE:
  ✓ Analyze 16 bars of reference (drop section)
  ✓ Create drum rack with 4 sounds (kick, snare, hihat, perc)
  ✓ Create bass patch (simple subtractive synth)
  ✓ Program 16-bar MIDI loop
  ✘ Full arrangement (out of scope for POC)
  ✘ Advanced effects (reverb sends, etc.)

SUCCESS CRITERIA:
  - Drum rack loads in Ableton without errors
  - Bass patch produces similar timbre to reference
  - 16-bar loop demonstrates i_o "feel"
  - Similarity score > 0.70 for POC
```

### 4.2 Testing Protocol
```pseudocode
TEST 1: Audio Analysis Accuracy
  INPUT: Reference track
  EXPECTED: Correct tempo (±1 BPM), key detection, onset detection
  VERIFY: Manual inspection of analysis JSON

TEST 2: Drum Rack Functionality
  INPUT: Generated drum_rack.adg
  EXPECTED: Loads in Ableton, all pads trigger, macros work
  VERIFY: Manual playback in Ableton

TEST 3: Bass Patch Quality
  INPUT: Generated bass preset
  EXPECTED: Similar spectral content to reference
  VERIFY: FFT comparison, listening test

TEST 4: MIDI Programming
  INPUT: Generated MIDI clips
  EXPECTED: Rhythmically accurate, musically coherent
  VERIFY: Grid alignment, groove feel

TEST 5: End-to-End Workflow
  INPUT: Reference track URL
  EXPECTED: Automated pipeline produces Ableton project
  VERIFY: Run full CrewAI crew, inspect Live Set
```

---

## PHASE 5: ITERATION & REFINEMENT

### 5.1 Similarity Metrics
```pseudocode
FUNCTION: calculate_similarity(output, reference)

  # Spectral similarity
  spec_sim = cosine_similarity(
    librosa.feature.melspectrogram(output),
    librosa.feature.melspectrogram(reference)
  )

  # Rhythmic similarity
  rhythm_sim = onset_correlation(
    librosa.onset.onset_strength(output),
    librosa.onset.onset_strength(reference)
  )

  # Harmonic similarity
  harm_sim = chroma_similarity(
    librosa.feature.chroma_cqt(output),
    librosa.feature.chroma_cqt(reference)
  )

  # Weighted average
  total_sim = (
    0.4 * spec_sim +
    0.3 * rhythm_sim +
    0.3 * harm_sim
  )

  RETURN {
    "score": total_sim,
    "spectral": spec_sim,
    "rhythmic": rhythm_sim,
    "harmonic": harm_sim
  }
```

### 5.2 Improvement Loop
```pseudocode
WHILE similarity_score < target_threshold:

  # Get AI suggestions
  suggestions = qa_specialist.analyze_differences(output, reference)

  # Categorize issues
  IF suggestions.contains("kick too soft"):
    ADJUST drum_rack.kick.compressor.threshold -= 3dB

  IF suggestions.contains("bass lacks harmonics"):
    ADJUST bass_preset.osc_2.level += 10%
    ADJUST bass_preset.filter.cutoff += 200Hz

  IF suggestions.contains("arrangement too rigid"):
    ADD groove_randomization(midi_clips, amount=5%)

  # Re-render and test
  output = render_new_version(adjustments)
  similarity_score = calculate_similarity(output, reference)

  ITERATION_COUNT += 1

  IF ITERATION_COUNT > MAX_ITERATIONS:
    BREAK  # Manual intervention needed
  END IF

END WHILE
```

---

## SEQUENTIAL CHECKLIST (Working Backwards)

### ✅ **MILESTONE 0: Infrastructure Ready**
- [ ] Decision made: Fresh FastMCP project vs. fix ableton-mcp
- [ ] Python 3.12 + uv project initialized
- [ ] All packages installed (librosa, basic-pitch, pedalboard, fastmcp, crewai)
- [ ] Langflow 1.7 installed and running locally
- [ ] AbletonOSC + pylive connected to Ableton Live
- [ ] Textual TUI monitoring dashboard created

### ✅ **MILESTONE 1: Reference Analyzed**
- [ ] Reference track downloaded (44.1kHz WAV)
- [ ] Stems separated (drums, bass isolated)
- [ ] Drum profile JSON generated (kick/snare/hat/perc specs)
- [ ] Bass profile JSON generated (synth params, envelope, FX)
- [ ] Arrangement map JSON created (sections, energy, patterns)

### ✅ **MILESTONE 2: Sounds Designed**
- [ ] Drum samples selected/synthesized matching profile
- [ ] Drum rack template created with 8 pads
- [ ] Drum rack effects chain implemented
- [ ] Drum rack macros mapped (8 macros)
- [ ] Bass synth preset created (Wavetable or Analog)
- [ ] Bass effects chain implemented (sidechain, saturator, EQ)

### ✅ **MILESTONE 3: FastMCP Operational**
- [ ] FastMCP server running (`python -m io_assistant.server`)
- [ ] MCP tools tested (analyze, design, arrange, compare)
- [ ] CrewAI agents defined and tested individually
- [ ] CrewAI crew orchestration working end-to-end
- [ ] Langflow visual flow created and validated

### ✅ **MILESTONE 4: POC Complete**
- [ ] 16-bar drum loop programmed in Ableton
- [ ] 16-bar bass loop programmed in Ableton
- [ ] Drum rack .adg file loads correctly
- [ ] Bass preset sounds similar to reference
- [ ] Manual listening test passes (subjective i_o feel)

### ✅ **MILESTONE 5: Quality Validated**
- [ ] Similarity score calculated (>0.70 for POC)
- [ ] Spectral analysis shows similar frequency distribution
- [ ] Rhythmic analysis shows matching groove
- [ ] At least 2 iteration cycles completed
- [ ] Final output exported as audio file

### ✅ **MILESTONE 6: Production Ready**
- [ ] Full arrangement recreated (intro → drop → breakdown → drop)
- [ ] All sections programmed with variation
- [ ] Automation curves added (filter sweeps, energy builds)
- [ ] Mixing completed (volume balance, EQ, compression)
- [ ] Final similarity score >0.85
- [ ] Documentation created (workflow, presets, lessons learned)

---

## NEXT ACTIONS (In Order)

```bash
# 1. Initialize FastMCP project
mkdir -p ~/io-production-assistant
cd ~/io-production-assistant
uv init --python 3.12

# 2. Add dependencies
uv add fastmcp crewai librosa basic-pitch pedalboard pylive signalflow langflow textual mido

# 3. Download reference track
uv add yt-dlp
uv run yt-dlp -x --audio-format wav "https://www.youtube.com/watch?v=9GOLJJrAeb4" -o "data/references/io_as_rush_comes.wav"

# 4. Start Langflow
uv run langflow run

# 5. Create initial analysis script
# (See Phase 1 pseudocode)

# 6. Test ableton_device_creator integration
uv add ableton-device-creator
```

---

## KEY DECISIONS TO MAKE NOW

1. **Fresh project or fix existing?**
   - Recommend: Fresh FastMCP project (cleaner, faster iteration)

2. **Sample-based or synthesized drums?**
   - Recommend: Hybrid (synthesize kick, use samples for snare/hats)

3. **Langflow vs. direct CrewAI?**
   - Recommend: Start with direct CrewAI, add Langflow for visualization later

4. **Local LLM (Ollama) or API (Claude)?**
   - Recommend: Claude API for planning agents (better reasoning)

5. **Target similarity threshold?**
   - Recommend: 0.70 for POC, 0.85 for production

---

## PRODUCER MINDSET NOTES

**Think like i_o:**
- Hypnotic repetition with subtle variation
- Dark, industrial textures
- Deep sub-bass foundation
- Precise, punchy drums
- Atmospheric builds with tension

**Think like deadmau5:**
- Meticulous sound design
- Layering for depth
- Automation for movement
- Clean mix with headroom
- Signature bass tones

**Think like no mana:**
- Experimental sound selection
- Complex rhythmic patterns
- Heavy processing/distortion
- Unique transitions
- Genre-blending techniques

---

**READY TO PROCEED?** Start with Milestone 0 decisions.
