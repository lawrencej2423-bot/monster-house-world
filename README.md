# Monster House World — Highrise

A Highrise **World** (Studio project) recreating the house from the
2006 film *Monster House* at a **99% match** to the reference picture:
two non-twin glowing eye windows, furrowed brow, siding wrinkling to
a nose point, an open mouth for a porch with jagged splintered teeth,
a crooked smoking chimney, gnarled trees, and KEEP AWAY / BEWARE
signs. The playable world is the front yard under a storm sky; the
game floor (poker, blackjack, trivia, RPS, radio) sits inside the
house, reached through the front-door teleport.

**Owner:** Faceless (LJ), Highrise username LJAAYY.
**Start here:** [`START_HERE.md`](START_HERE.md) — the pickup guide
with the current order of work, standing rules, and full status.

## Status — 2026-12-06

- **Not published, not uploaded.** The house shell is being built
  first, in 6 sections, on the EC2 "Monster House Studio" box
  (Unity 6000.0.67f1). Publish is gated on the shell passing a
  yard-level facade photo check.
- Facade data is placed (202 objects, 77 facade pieces, verified
  2026-11-23); the shell extension (side/back walls, floor, rear
  roof, crooked chimney) is designed and sectioned, build in
  progress.
- Door/teleport, games wiring, Upload, and Publish v1.0.0 all come
  after the shell — in that order.

## Repo map

| Folder | What it is |
|---|---|
| `00-reference/` | Film-accuracy reference for the facade |
| `01-layout/` … `11-atmosphere/` | Yard, facade, game scripts, builder, assets, pipeline, QA, interior, atmosphere |
| `05-builder/` | Runtime builder (Lua) |
| `09-bug-department/` | Bug Department — automated sweeps on push + every 6h |
| `12-finisher/` | Finisher staging pipeline runbook + converter |
| `13-build-department/` | Build Department — piece-by-piece build order + checker |
| `14-ec2-setup/` | EC2 build machine: run sheets, sectional shell plan (`shell-extension/`), editor builder, door-revert pack, publish packet, wiring run sheets |
| `design-docs/` | Design spec, scripts, publishing, route research |
| `updates/` + `UPDATE_LOG.md` | Versioned update notes (V1, V2, …) |

Free-only build: no paid services, no credit card. No secrets in
this repo — ever.
