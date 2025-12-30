# Research Complete: Ableton Jarvis Design

## User Requirements (Confirmed)
- Beginner: 1 month Ableton, new Push 3
- Goal: i_o/No Mana techno + Anjunabeats vocals
- Start: Drums (hard kicks, rumble bass)
- AI Role: Executor ("Jarvis"), not teacher

---

## Design Decision Summary

| Question | Decision | Rationale |
|----------|----------|-----------|
| **Base** | Fork ableton-mcp | MCP ready, extensible |
| **Protocol** | TCP sockets | Reliable, proven |
| **Tool Level** | High-level compounds | Beginner-friendly |
| **Push 3** | Read-only state | Learn first, control later |
| **Drums** | 3 core tools first | Focus on essentials |
| **Knowledge** | Embedded i_o/No Mana patterns | Code-based, maintainable |
| **Vocals** | User provides, AI processes | Legal/simple |
| **Errors** | Auto-fix + guidance | Reduces friction |

---

## Recommended Stack

```
Claude Desktop
    ↓ stdio
MCP Server (forked ableton-mcp)
    ├── Drum tools (i_o style)
    ├── Push 3 context
    └── Device creator bridge
    ↓ TCP 9877
Remote Script (AbletonJarvis)
    ├── Socket server
    ├── LOM access
    └── Push 3 ControlSurface
    ↓
Live 12 + Push 3
```

---

## First 5 Tools

1. `create_techno_drum_track` - Full drum setup
2. `write_kick_pattern` - i_o style patterns
3. `add_rumble_bass` - Sub bass + sidechain
4. `get_push_state` - Read current mode
5. `suggest_push_action` - Context help

---

## Timeline

- **Week 1**: Infrastructure + drums (tools 1-3)
- **Week 2**: Push 3 + vocals
- **Week 3**: Polish + testing

---

## Implementation Ready

All research complete. Proceed to scaffolding? ✅
