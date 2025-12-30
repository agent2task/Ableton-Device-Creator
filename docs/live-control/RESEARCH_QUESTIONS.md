# Design Research: Ableton Jarvis AI Assistant

**User Context**: Beginner (1 month Ableton, new Push 3), wants i_o/No Mana techno + Anjunabeats vocals, needs AI to execute tasks (drums-first).

---

## Critical Design Questions

### 1. Architecture Choice

Given the requirements, which base to build on?

| Option | Pros | Cons | Verdict |
|--------|------|------|---------|
| **Fork ableton-mcp** | MCP ready, proven, can extend | Limited LOM coverage | ✅ **RECOMMENDED** |
| **Use AbletonOSC + build MCP** | Full LOM access | More integration work | ⚠️ Backup plan |
| **Build from scratch** | Ultimate control | 2+ weeks, reinvents wheel | ❌ Too slow |

**Decision**: Fork ableton-mcp, add drum tools + Push 3 context

---

### 2. Tool Complexity for Beginners

Should tools be high-level or granular?

**For a beginner, high-level compound tools work better**:

| Level | Example | User Experience |
|-------|---------|-----------------|
| **High** ✅ | `create_techno_drums()` | "Make techno drums" → Done! |
| **Mid** | `create_track()` + `load_device()` + `write_pattern()` | Multi-step, confusing |
| **Low** ❌ | `set_track_param()` 1 at a time | Tedious, error-prone |

**Decision**: Start with high-level tools, expose lower-level as user learns

---

### 3. Push 3 Integration Depth

Since user is Push 3 beginner, how much integration?

| Integration | What User Gets | Effort |
|-------------|----------------|--------|
| **None** | AI controls Live only | Low |
| **Read-only** ✅ | AI knows Push state, gives guidance | Medium |
| **Full control** | AI changes Push modes, LEDs | High |

**Decision**: Read-only for v1 (get_push_state, suggest_push_action)

---

### 4. Drum-First Tool Prioritization

Which drum tools to build first?

**Priority Matrix** (High to Low):

1. ✅ **create_techno_drum_track** - Full setup with one command
2. ✅ **write_kick_pattern** - i_o style patterns
3. ✅ **add_rumble_bass** - Essential for techno
4. ⚠️ **setup_drum_bus** - Nice-to-have processing
5. ⏸️ **load_drum_sample** - Can use browser manually for now

**Decision**: Build 1-3 first, defer 4-5 to v2

---

### 5. Knowledge Base Approach

How should AI know about i_o/No Mana production?

| Approach | Example | Maintenance |
|----------|---------|-------------|
| **Embedded in tools** ✅ | Kick pattern has i_o presets | Low, code-based |
| **External docs** | AI reads production guides | High, manual updates |
| **User teaches** | User provides references each time | High friction |

**Decision**: Embed techno knowledge in drum pattern library

---

### 6. Vocal Sampling Strategy

How to handle Anjunabeats vocal sampling?

**Options**:
1. User provides audio clips → AI slices/loads
2. AI extracts from reference tracks (legal concerns)
3. User downloads vocals → AI processes

**Decision**: Option 1 for v1 (user provides clips, AI processes)

---

### 7. Error Handling for Beginners

When things go wrong, what does AI say?

| Style | Example | User Experience |
|-------|---------|-----------------|
| **Technical** ❌ | "LOM path object_id=127 not found" | Confusing |
| **Guiding** ✅ | "Track 2 doesn't exist yet. Want me to create it?" | Helpful |
| **Auto-fix** ⚡ | AI creates track automatically | Seamless |

**Decision**: Auto-fix where safe, guiding errors otherwise

---

## Answers to Original Questions

### Protocol (Q1-4)
- ✅ TCP sockets (ableton-mcp pattern)
- ✅ Fixed port 9877
- ✅ Bidirectional (AI reads Push state)
- ✅ Auto-reconnect on Live restart

### Remote Script (Q5-8)
- Python 3.11 (Live 12 bundled)
- Live 12 only (no backward compat needed)
- Control Surface (full LOM access)
- Bundled in this repo

### MCP Server (Q9-12)
- Monolithic server (simpler for single user)
- Async (better I/O for socket communication)
- High-level tools (beginner-friendly)
- No state caching (always fresh data)

### Push 3 (Q13-16)
- High priority (user is learning it)
- Mode detection via LOM ControlSurface
- Computer mode only (no standalone)
- No LED control in v1

### Device Creation (Q17-19)
- Direct injection via LOM (best UX)
- Templates in project (bundled)
- No hot reload (manual refresh in Live)

### AI Context (Q20-23)
- Hybrid: JSON + natural language
- Yes, embed i_o/No Mana knowledge
- Guiding errors + auto-fix
- Multi-step via high-level compound tools

### Security (Q24-26)
- Confirmation for destructive ops
- No limits (user controls their own DAW)
- No sandboxing (trusted environment)

### Development (Q27-30)
- Manual testing (project philosophy)
- Live 12 only
- Single user (optimized for your workflow)
- Fork and diverge from ableton-mcp

---

## Research Completion: Final Recommendation

### Recommended Stack

```
┌─────────────────────────────────────────┐
│        Claude Desktop / Cursor          │
│                                         │
│  "Create i_o techno drums"              │
└────────────────┬────────────────────────┘
                 │ stdio
                 ▼
┌─────────────────────────────────────────┐
│  MCP Server (ableton-mcp fork)          │
│                                         │
│  + Drum Tools (i_o/No Mana)             │
│  + Push 3 Context                       │
│  + Device Creator Bridge                │
└────────────────┬────────────────────────┘
                 │ TCP 9877
                 ▼
┌─────────────────────────────────────────┐
│  Remote Script (AbletonJarvis)          │
│                                         │
│  + Socket Server                        │
│  + LOM Access                           │
│  + Push 3 ControlSurface                │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│       Ableton Live 12 + Push 3          │
└─────────────────────────────────────────┘
```

### First 5 Tools to Build

1. **create_techno_drum_track**
   - Creates MIDI track
   - Loads drum rack with i_o samples
   - Sets up routing

2. **write_kick_pattern**
   - Styles: 4-on-floor, half-time, rolling
   - Ghost notes option
   - BPM-aware (128 default)

3. **add_rumble_bass**
   - Sub + mid layer
   - Sidechain to kick
   - Filter automation

4. **get_push_state**
   - Current mode
   - Selected track
   - Scale/root

5. **suggest_push_action**
   - Context-aware help
   - "Press pad X for Y"

### Timeline

**Week 1**: Core infrastructure + tools 1-3
**Week 2**: Push 3 tools (4-5) + vocal sampling basics
**Week 3**: Refinement + user testing

---

## Next Step

Proceed to implementation with this design?
