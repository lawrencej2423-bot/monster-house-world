# Bug Department Audit — BEFORE (Monster House vs film reference)
Date: 2026-12-19 00:55 PST (LJ order: spend tonight making the world as close to the reference as possible; Bug Department audits for before/after)
Auditor: Bug Department crew. Evidence viewed directly, not from logs.

## Evidence
- Latest in-app screenshot (viewed): `workspace/user/files/011C02EF-AA41-4B2D-B5AC-DE0519802109-photo-6C364242-EECC-4224-A10B-A3A3C631183A.jpg` (LJ, 2026-12-19 00:50 PST, in-app clock 12:49). High three-quarter view down the walkway; avatar on path; house fills upper frame.
- Checklist: `ec2-setup/HR_VIEW_CHECKLIST.md` (PASS only if seen in app).
- Design/reference: `DESIGN.md` §2 (crooked looming house, eyes=upper windows, mouth=door/porch, bare twisted tree, dead lawn, dim amber inside) + standing film-reference notes in `~/memory/topics/monster-house-world.md`.
- Prior verdicts: 2026-12-09 eyes orange pass / facade dark; 2026-12-18 11:02 grass weird, trees poles, moon billboard; 2026-12-18 18:40 trees fake, eyes dead; Dec 18 evening fix (372 tree pieces, eye emission ×3.0, lawn lift, walkway V2, FacadeFill 40, teeth/porch textures) uploaded 22:11 PST.
- LJ verdict on this shot: "The lighting is dark asf bro increase lighting by 35%" — and clarified: world in general, NOT the eyes.

## Scores (PASS / PARTIAL / FAIL / UNVERIFIED, with % closeness per line)
| # | Line | Verdict | % | Evidence in shot |
|---|------|---------|---|------------------|
| 1 | Eyes — glow/color/shape/non-twin | PARTIAL | 55 | Both glow again, but blown pale yellow-white, not orange #FFA63D (emission ×3.0 overshot). Shapes read as two flat rectangles; left-flat vs right-dormer difference barely visible at this angle; no angry slant. |
| 2 | Brow / roofline | PARTIAL | 50 | Shingle texture reads clearly on both roof planes (best texture in frame). But brow band under eave is a flat black strip; no scowling brow slope reads; roof reads as two flat slabs, ridge/chimney not visible. |
| 3 | Siding grain / wrinkles / nose | FAIL | 25 | Front wall near-black; no plank lines or grain readable. Wrinkle pieces show only as faint horizontal stripes beside eyes — stripes, not folds pulling to a nose point. Nose point not identifiable. |
| 4 | Mouth / porch / teeth | FAIL | 20 | Porch band reads as a dark grey slab with small black rectangles. Teeth do not read as grey-blue splintered boards; mouth does not read as an open mouth. Porch plank texture not visible. |
| 5 | Door glow | FAIL | 10 | No yellow door glow visible anywhere in frame. Film reference: warm door light is one of only two warm sources. |
| 6 | Chimney crooked / smoke | UNVERIFIED | — | Chimney not visible in this framing (top of frame cuts at roof). Cannot score; needs zoomed-out/head-on shot. |
| 7 | Signs KEEP AWAY / BEWARE | FAIL | 15 | Two small dark squares on lawn either side of walkway; text unreadable, signs do not read as signs. Sign lights (recreated Dec 18) not visibly lifting them. |
| 8 | Trees gnarled / bare / framing | PARTIAL | 55 | Bare = correct. Right tree now has forked branches and root flare, frames house. But trunk still reads as a thick straight cylinder with branch stubs; left tree mostly cropped; clawing-over-roof silhouette weak; thin branch lines on roof read as scratches. |
| 9 | Lawn patchy dead | PARTIAL | 60 | Olive dead-grass color now reads (huge improvement from near-black). Still flat/uniform — patchiness and dirt variation not visible; no edge definition against fence/street. |
| 10 | Walkway separation | PARTIAL | 75 | Pale concrete reads clearly against lawn, avatar scale works. Too wide, too clean/uniform, slab-like; no cracks/joints; round apron at bottom reads odd. |
| 11 | Moon size / color / veils | UNVERIFIED | — | Moon not in frame. Dec 18 shrink/veil fix cannot be judged from this shot. |
| 12 | Sky / storm | PARTIAL | 45 | Dark night sky, no daylight washout — correct direction. No storm clouds/lightning visible; sky reads flat black. |
| 13 | Overall lighting / darkness | FAIL | 30 | LJ's own call: too dark. Facade, porch, teeth, signs all crushed to black despite FacadeFill 40; only eyes, walkway, lawn, shingles separate. +35% world lighting ordered and in session. |
| 14 | Zoom-out roof clearance | PARTIAL | 50 | Roof planes visible, but frame top is UI/black band; ridge peak and chimney clearance still unproven. Needs the zoomed-out shot. |
| 15 | Edge depth / no placeholders | PARTIAL | 55 | White placeholders gone; fences/trees give some depth. Side edges fall to black void; no neighbouring-house/street depth; two dark sign squares read as placeholders. |

## Overall closeness: ~42%
Reasoning: silhouette basics are present (two glowing eyes, shingled roof, bare trees framing, dead lawn, pale walkway) and Dec 18 fixes visibly landed (eyes back, lawn olive, walkway reads, branches exist). But the face itself — the thing that makes it Monster House — does not read: no orange eyes, no brow scowl, no siding folds/nose, no mouth with teeth, no door glow, no readable signs, and overall darkness crushes the facade. Weighted toward face lines (1,3,4,5,7,13 all ≤55), the world is under halfway to the reference. Yard lines (9,10) are the strongest.

## Ranked fix list for tonight
1. **World lighting +35%** (already ordered/running; eyes untouched per LJ): ambient, moonlight, FacadeFill, sign + mouth lights. Re-shoot after; this gates judging everything else.
2. **Mouth/teeth read**: after lighting, if teeth still black blocks, raise mouthteethlight further / lighten tooth variants; teeth must read grey-blue splintered against black mouth.
3. **Door glow**: verify door light exists and reads yellow; add/restore if missing (same Dec 6 light-loss pattern as sign/mouth lights).
4. **Siding/wrinkles**: check MH_SidingDark tint and wrinkle contrast under new lighting; folds must pull to nose, not stripe. Consider lightening siding tint if grain still invisible.
5. **Signs**: sign light intensity/aim + sign material brightness; text must read at least close-up. Text size change needs LJ say-so.
6. **Eye color** (flagged, LJ decision): eyes blown pale at ×3.0; ×2.0 was the pre-authorized step to restore orange, but LJ said tonight's change is world-only, not eyes. Do not change without his word.
7. **Trees**: trunk taper/kink still cylinder-like on right; branch stubs on roof read as scratches. Secondary after face reads.
8. **Walkway/lawn detail**: cracks/joints on walkway, patch variation on lawn. Polish, last.
9. **Verification shots owed**: head-on from spawn (full facade) + zoomed-out (ridge/chimney/moon) — chimney, moon, roof clearance are UNVERIFIED until then.

## After-audit method
Same 15 lines, same evidence rule (seen in app only), scored on LJ's post-fix screenshots. Target: every face line ≥ PARTIAL with orange eyes, readable teeth/signs, door glow present.
