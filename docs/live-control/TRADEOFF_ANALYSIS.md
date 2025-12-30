# Deep Research: Existing Projects Tradeoff Analysis

Investigation of existing projects and APIs to determine whether to use, extend, or build from scratch.

---

## Executive Summary

After researching all sources, here's the decision matrix:

| Approach | Best For | Effort | Flexibility | Push 3 Support |
|----------|----------|--------|-------------|----------------|
| **Use ableton-mcp** | Fastest MCP + AI | Low | Medium | ❌ None |
| **Use AbletonOSC + pylive** | General automation | Low | High | ❌ None |
| **Fork ableton-mcp + extend** | AI + Push 3 | Medium | High | ✅ Can add |
| **Build MCP over AbletonOSC** | Best of both | Medium | Very High | ✅ Can add |
| **Build from scratch** | Full control | High | Maximum | ✅ Native |

**Recommendation**: Fork ableton-mcp, add OSC layer for richer LOM access, integrate push2-python for Push 3 state.

---

## Project Analysis

### 1. AbletonOSC (ideoforms)

**Repository**: https://github.com/ideoforms/AbletonOSC

**What it is**:
- MIDI Remote Script that exposes Live Object Model via OSC
- Listens on UDP port 11000, responds on 11001
- Aims to expose entire LOM API

**Architecture**:
```
Python Script ─────►  OSC Messages ─────►  AbletonOSC Remote Script
     │                (UDP 11000)                    │
     │                                                ▼
     ◄──────────────  OSC Responses ◄────────  Live Object Model
                      (UDP 11001)
```

**API Coverage**:
- ✅ Application API (tempo, transport, cue points)
- ✅ Song API (scenes, tracks, clips)
- ✅ Track API (volume, pan, devices)
- ✅ Clip API (notes, properties)
- ✅ Device API (parameters)
- ✅ MidiMap API
- ❌ Push-specific state

**Pros**:
- Comprehensive LOM coverage
- Well-documented OSC endpoints
- MIT licensed
- pylive wrapper exists for Pythonic API
- 14 contributors, active maintenance

**Cons**:
- No Push 3 awareness
- UDP (unreliable for critical commands)
- No MCP integration
- Requires separate Remote Script installation

**Lines of Code**: ~2,500 (Remote Script Python)

---

### 2. ableton-mcp (ahujasid)

**Repository**: https://github.com/ahujasid/ableton-mcp

**What it is**:
- MCP server for Claude/Cursor integration
- Socket-based Remote Script (TCP, not OSC)
- JSON command/response protocol

**Architecture**:
```
Claude/Cursor ──stdio──► MCP Server ──TCP Socket──► Remote Script
                              │                          │
                              │                          ▼
                              ◄─────── JSON ◄────── Live API
```

**Components**:
1. `Ableton_Remote_Script/__init__.py` - Control Surface in Live
2. `server.py` - MCP server handling tools

**Capabilities**:
- ✅ Get session info
- ✅ Create MIDI/audio tracks
- ✅ Load instruments/effects from browser
- ✅ Create/edit MIDI clips
- ✅ Add notes
- ✅ Transport control
- ✅ Work with rack chains (PR #50)
- ❌ Full LOM coverage
- ❌ Push state awareness

**Pros**:
- Already works with Claude Desktop + Cursor
- TCP (reliable delivery)
- Active development (PR #50 adds rack chains)
- Simple JSON protocol
- MIT licensed

**Cons**:
- Limited LOM coverage vs AbletonOSC
- No Push 3 integration
- Only 3 contributors
- Newer project (less battle-tested)

**Lines of Code**: ~1,000

---

### 3. push2-python (ffont)

**Repository**: https://github.com/ffont/push2-python

**What it is**:
- Direct Python interface to Push 2 hardware
- USB/MIDI control of pads, encoders, buttons, display
- Includes simulator for development without hardware

**Key Features**:
- Pad/button handlers
- LED color control
- Display rendering (static + dynamic)
- Touchstrip control
- Cross-platform (Mac/Win/Linux)

**Limitations**:
- Push 2 only, needs adaptation for Push 3
- Direct hardware control, bypasses Live integration
- Useful for standalone Push apps, not Live control

**Relevance**:
- Could provide Push 3 state reading
- Would need significant work to integrate
- Better for "Push as standalone instrument" use case

---

### 4. push-interface (Ableton Official)

**Repository**: https://github.com/Ableton/push-interface

**What it is**:
- Official Push 2 MIDI and Display Interface Manual
- Hardware specification documentation
- **Not code**, just specifications

**Contents**:
- MIDI CC mappings for all buttons/pads
- Display protocol (USB bulk transfer)
- SysEx commands for mode changes

**Relevance**:
- Authoritative source for Push protocol
- Needed if building direct Push interface
- Push 3 may have different protocol (no docs yet)

**Note**: Document is for Push 2. Push 3 differences:
- Has MPE support
- Has standalone mode
- Different display resolution
- Audio interface built-in

---

### 5. Live Object Model (Official)

**Documentation**: https://docs.cycling74.com/apiref/lom/

**What it is**:
- Official API reference for controlling Live
- Hierarchy of objects: Application → Song → Track → Clip → Device
- Same API used by Max for Live and Remote Scripts

**Key Objects for Push 3 + AI**:
- `Song` - Transport, tempo, scenes
- `Track` - Volume, pan, arm, devices
- `Clip` - Notes, loop, playing_status
- `Device` - Parameters, enabled
- `DrumPad` - Pad state in drum racks
- `ControlSurface` - Access to control surfaces (possibly Push)

**Critical Insight**:
The `ControlSurface` class can access Push 3's state:
> "A ControlSurface can be reached by the root path control_surfaces N"

This may allow reading Push 3's current mode!

---

### 6. Ableton DSP (Max for Live)

**Documentation**: https://docs.cycling74.com/userguide/abl/

**What it is**:
- Max for Live objects wrapping Live's DSP
- `abl.device.*` - Full device wrappers
- `abl.dsp.*` - Individual DSP components

**Relevance**:
- Not directly relevant for MCP/OSC control
- Could be used if building Max for Live integration
- Shows Ableton's DSP architecture

---

### 7. Ableton-Device-Creator (Current Project)

**Repository**: https://github.com/ben-juodvalkis/Ableton-Device-Creator

**What it is**:
- Python library for creating .adg/.adv files
- Offline file manipulation, no Live connection
- Drum racks, samplers, macro mapping

**Relevance**:
- Complements real-time control
- Could create devices that MCP then loads
- Existing codebase to extend

---

## Integration Strategies

### Strategy A: Minimal (Use ableton-mcp as-is)

```
Claude ──► ableton-mcp ──► Live
```

**Effort**: 1 hour (just configure)
**Push 3**: None
**Customization**: None

### Strategy B: MCP + AbletonOSC Hybrid

```
Claude ──► Custom MCP ──┬──► ableton-mcp Remote Script (tracks, clips)
                        └──► AbletonOSC (full LOM queries)
```

**Effort**: 2-3 days
**Push 3**: Via ControlSurface LOM query
**Customization**: High

### Strategy C: Fork & Extend ableton-mcp

```
Claude ──► Forked MCP ──► Extended Remote Script ──► Live + Push state
```

**Effort**: 1-2 days
**Push 3**: Add via LOM ControlSurface
**Customization**: Medium-High

### Strategy D: Build Fresh with Best Practices

```
Claude ──► New MCP Server ──► New Remote Script (OSC-like design)
                 │
                 ▼
          push2-python (Push hardware state)
```

**Effort**: 1-2 weeks
**Push 3**: Native support
**Customization**: Maximum

---

## Push 3 Specific Considerations

### Computer Mode vs Standalone

| Mode | Live Running | AI Control | Use Case |
|------|-------------|------------|----------|
| Computer | Yes | ✅ Full | Production with DAW |
| Standalone | No | ❌ None* | Jamming, sketching |

*Standalone requires MPE MIDI connection, no LOM.

### Accessing Push 3 State

Two approaches:

1. **Via LOM ControlSurface** (preferred for Live integration)
   ```python
   # In Remote Script
   control_surface = self.canonical_parent.control_surfaces()[N]
   # Access current mode, selected track, etc.
   ```

2. **Via push2-python** (for direct hardware access)
   ```python
   import push2_python
   push = push2_python.Push2()
   # Direct button/pad/display control
   ```

### Push 3 Differences from Push 2
- MPE (Polyphonic Expression) - can affect note input
- Built-in audio interface - affects I/O routing
- Standalone mode - different firmware state
- Higher resolution display - different rendering

---

## Recommendation

### For Your Use Case (AI Assistant + Push 3 + Live 12)

**Recommended: Strategy C (Fork & Extend ableton-mcp)**

Why:
1. **Fastest to "AI talking to Live"** - already works
2. **Can add Push 3 context** - via ControlSurface LOM
3. **MIT licensed** - no legal issues
4. **Active community** - PR #50 shows ongoing development
5. **Integrates with Device Creator** - can call existing code

### Implementation Path

```
Week 1:
├── Fork ableton-mcp
├── Test with Claude Desktop
├── Add push_state tool (query ControlSurface)
└── Add device_creator bridge

Week 2:
├── Expand LOM coverage (match AbletonOSC)
├── Add Push 3 specific workflows
└── Test & iterate
```

### Alternative if you want maximum control:

**Strategy D** - Build fresh, but use:
- AbletonOSC's OSC endpoint design as reference
- ableton-mcp's MCP server pattern as reference
- push2-python patterns for Push hardware (if needed)

---

## Open Questions for You

1. **Standalone Push 3**: Do you need AI help when Push is not connected to computer?

2. **Deep Push Integration**: Do you want AI to control Push LEDs/display, or just observe state?

3. **Device Creation**: Should created devices auto-load into Live, or is file-drop okay?

4. **Latency Tolerance**: Is ~50ms response time acceptable? (TCP socket overhead)

5. **Multiple Instances**: Do you ever run multiple Live instances?
