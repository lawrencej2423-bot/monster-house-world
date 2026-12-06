# GITHUB PUSH LIST — monster-house-world (one-pass push for the next browser session)

Repo: `lawrencej2423-bot/monster-house-world` (public) — https://github.com/lawrencej2423-bot/monster-house-world
Local mirror: `~/workspace/highrise-bot/world-building/repo/` (not a git clone — pushes go through the GitHub web UI in the browser session).
Prepared 2026-11-23 evening (PST) by the repo-sync crew. Push Section 1 in one pass; Section 2 only after a 10-second check against the live repo file (it may already be up).

## Section 1 — definite pushes (new or changed tonight)

| Local file | Repo destination | Size | Note |
|---|---|---|---|
| `PASS_OFF.md` | `PASS_OFF.md` (repo root) | 10,338 B | New. Full handoff for the next AI: access map, verified state, hard lessons, remaining steps, deploy order. No secrets. |
| `PASS_OFF.txt` | `PASS_OFF.txt` (repo root) | 15,288 B | New. Plain-language twin of the handoff (prose, no markdown), incl. the exit-door regression + revert plan and the publish-no-games decision. |
| `PASTE_PROMPT.txt` | `PASTE_PROMPT.txt` (repo root) | 1,910 B | New. The copy-paste prompt LJ hands to another AI; points it at START_HERE.md + PASS_OFF.txt. |
| `10-interior/TeleportDoor.lua` | `10-interior/TeleportDoor.lua` | 10,514 B | Door-revert STAGED here tonight: DOORS key is `TeleportDoor_InteriorExit` again (the rename to `ExitDoor_Trigger` is reverted). The desktop run pulls the script from GitHub, so this push must land before that run. Replaced repo copy backed up at `ec2-setup/door-revert/repo-TeleportDoor.lua.pre-revert.bak`. |

## Section 2 — changed earlier today; verify against live repo before pushing

| Local file | Repo destination | Size | Note |
|---|---|---|---|
| `05-builder/builder.lua` | `05-builder/builder.lua` | 19,120 B | Patched today (module field reads + real require error logging; Object.Instantiate failure logging). Local patch was never confirmed re-pushed. |
| `12-finisher/convert_placements.py` | `12-finisher/convert_placements.py` | 14,075 B | Patched today (emits `PlacementList` global; LF line endings pinned). Same unconfirmed-push status as builder.lua. |
| `04-scripts-party-games/shared/PartyGameCommon.lua` | `04-scripts-party-games/shared/PartyGameCommon.lua` | 3,978 B | Interior-coordinate fix (+200 X anchor/podium tables). Believed already pushed — it reached the EC2 box via GitHub during the wiring run; push only if the live copy differs. |
| `.github/workflows/finisher.yml` | `.github/workflows/finisher.yml` | 13,482 B | Unity-version doc updates from this morning's docs crew (6000.0.67f1 pin; old-version step flagged). Push status unconfirmed. |
| `12-finisher/FINISHER_RUNBOOK.md` | `12-finisher/FINISHER_RUNBOOK.md` | 19,414 B | Same docs-crew Unity 6 update. Push status unconfirmed. |
| `design-docs/STUDIO_SETUP.md` | `design-docs/STUDIO_SETUP.md` | 9,661 B | Same docs-crew Unity 6 update. Push status unconfirmed. |

## Excluded (do not push)

- `12-finisher/__pycache__/convert_placements.cpython-312.pyc` — Python bytecode cache, not source.

## Verification performed (2026-11-23 ~18:40 PST)

- TeleportDoor.lua staging: repo copy is now byte-identical to `ec2-setup/door-revert/TeleportDoor.lua` (md5 `a3bcccb5352a1a7d6ba117b865215018` both); grep confirms `TeleportDoor_InteriorExit = {` present (line 82) and `ExitDoor_Trigger` absent (0 hits). Pre-revert repo copy preserved at `ec2-setup/door-revert/repo-TeleportDoor.lua.pre-revert.bak` (10,457 B, md5 `4cfc32ef3cd4c89b773bab9724423939`).
- Secrets scan over every file listed above: no assignment-style secret patterns (`password =`, `token =`, `api_key =`, etc.) and no known key shapes (`gsk_…`, `AKIA…`, `ghp_…`, `sk-…`, PEM headers). All "password" mentions are prose about the owner typing his own passwords; the only concrete reference is the SSM Parameter Store PATH `/EC2Rescue/Passwords/i-05a00e41468f1f56b` — a path, never a value.
- Sizes above are the on-disk sizes at preparation time.
