# Real-Time Ableton Live 12 + Push 3 AI Assistant

Build an AI assistant (Claude/Cursor) that helps you use Push 3 with Ableton Live 12 Suite.

---

## Analysis: Simplest Path

> **Recommended: Fork & Extend ableton-mcp**
>
> After reviewing the ecosystem, the **fastest path** to an AI assistant for Push 3 is:
> 1. Use **ableton-mcp** (already works with Claude/Cursor)
> 2. Add **Push 3 context** (current mode, selected pad, scale)
> 3. Extend with **device creation** from this project

**Why MCP-first?**
- Already tested with Claude Desktop & Cursor
- Socket-based Remote Script included (no AbletonOSC dependency)
- Two-way communication works today
- Active development (PR #50 adds rack chain tools)

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Your Machine                             │
│  ┌──────────────────┐    stdio    ┌──────────────────────┐   │
│  │ Claude Desktop   │ ◄────────► │  AbletonMCP Server   │   │
│  │   or Cursor      │            │                      │   │
│  └──────────────────┘            └──────────┬───────────┘   │
│                                              │ TCP Socket    │
│                                              ▼               │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │              Ableton Live 12                            │ │
│  │  ┌────────────────┐  ┌─────────────┐  ┌──────────────┐  │ │
│  │  │ Remote Script  │──│ Live Object │──│ Push 3 State │  │ │
│  │  │ (Socket Server)│  │   Model     │  │              │  │ │
│  │  └────────────────┘  └─────────────┘  └──────────────┘  │ │
│  └─────────────────────────────────────────────────────────┘ │
│                                                              │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │  ableton-device-creator (This Project)                  │ │
│  │  Creates .adg/.adv files that can be loaded into Live   │ │
│  └─────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────┘
```

---

## Integration Options

| Option | Pros | Cons |
|--------|------|------|
| **A) Vendor ableton-mcp** | Full control, can extend deeply | Maintenance burden |
| **B) Depend on ableton-mcp** | Less code, upstream updates | Limited customization |
| **C) Build from scratch** | Clean architecture | Most effort, reinventing wheel |

**Recommendation: Option A** — Fork to `src/ableton_device_creator/mcp/`

---

## Push 3 Note

Push 3 can run **standalone** (Native Mode) or connected to a computer.
For AI control, you need **Computer Mode** where Live runs on your Mac.

---

## Proposed Module Structure

```
src/ableton_device_creator/
├── mcp/
│   ├── __init__.py          # Module exports
│   ├── server.py             # MCP server
│   ├── push_tools.py         # Push 3 context
│   └── connection.py         # Socket client to Remote Script
│
remote_scripts/
└── AbletonDeviceCreator/
    ├── __init__.py           # Control Surface entry
    └── socket_server.py      # Command listener
```

---

## Example AI Workflows

### "Help me create a drum pattern"
```
User: "I want to create a techno kick pattern on Push 3"

Claude: "I can see you're in Drum Sequencer mode on Push 3. Here's how:
1. Select your kick pad (bottom-left, lit orange)
2. Use the grid to place kicks on beats 1, 5, 9, 13
3. Add ghost kicks on 7 and 15 at lower velocity

Want me to write these notes directly to the clip?"
```

### "Load my sample pack"
```
User: "Create a drum rack from my Kicks folder and load it"

Claude: [Uses create_drum_rack + load_device tools]
"Created '808_Kicks.adg' with 16 samples. Loading onto Track 1..."
```

---

## Key References

- [AbletonOSC](https://github.com/ideoforms/AbletonOSC) — OSC Remote Script
- [pylive](https://github.com/ideoforms/pylive) — Python wrapper for AbletonOSC
- [ableton-mcp](https://github.com/ahujasid/ableton-mcp) — MCP server for Live
- [Live Object Model](https://docs.cycling74.com/apiref/lom/) — Official API docs
- [DrivenByMoss Push 3](https://github.com/git-moss/DrivenByMoss-Documentation) — Push 3 documentation
