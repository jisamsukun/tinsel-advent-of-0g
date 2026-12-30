# Tinsel — an agent that remembers

Built during **Advent of 0G** (24–30 Dec 2026), one door a day, on
**0GM-2.0** via [pc.0g.ai](https://pc.0g.ai). Tinsel is a small helper
that tracks my projects — an MPC Unity daily routine, Daily Useless
stickman reels, and a house renovation — and remembers them across
sessions with no memory code of my own: no database, no vector store,
no RAG. The memory lives in the model account itself.

## Run it

```bash
export PC_0G_API_KEY=...   # your own pc.0g.ai key; never commit it
python3 tinsel.py "What was my Christmas wish?"
python3 tinsel.py "Save a reminder for tomorrow morning: run the MPC routine"
```

Every call goes to `https://router-api.0g.ai/v1` with model `0gm-2.0`
and the campaign header `X-0G-Source-Id: advent-of-0g`. Note: anyone
who chats with your agent writes to that account's memory, so run your
own key and treat it as a personal agent.

## What each door added

- **I The Mailroom** — first call; Tinsel learned my three projects and
  my Christmas wish.
- **II The Toy Factory** — a multi-turn conversation about the routine.
- **III The Library** — a >64K-token document saved to memory.
- **IV The Whispering Gallery** — asked from a fresh session; it quoted
  my wish back with the date I said it.
- **V The Workbench** — `0gm-memory` installed as an MCP server for my
  coding agent; saved a bench-notes session (why we chose SQLite).
- **VI The Reindeer Stables** — function calling: `add_to_gift_list`
  plus my own `save_project_reminder` tool (in `tinsel.py` above).
- **VII The Sleigh Launch** — this repo, published; the Door IV
  question asked once more (see Memory Card below).

## Memory Card (Door VII, asked again 30 Dec 2026)

- **What did you ask?** What was my Christmas wish? Quote my exact
  words and the date I told you.
- **Its answer:** Your Christmas wish was: **"My wish is farmed work
  pays out."** You told me this on **December 26, 2026**.
- **The date it quoted:** December 26, 2026
- Model `0gm-2.0`, header `X-0G-Source-Id: advent-of-0g`,
  response id `chatcmpl-0e84a80ad5654088b61028cd9699ac90`.

Same answer as Door IV, from a fresh call four days later — the wish
stuck. #Adventof0G
