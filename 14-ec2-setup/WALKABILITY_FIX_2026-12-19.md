# Monster House — Walkability Fix 2026-12-19

LJ voice 2026-12-19 13:50 PST: "in the world, it doesn't allow me to walk
anywhere." Avatar spawns on walkway (screenshot 759A394A, 13:46 PST) but
cannot walk. This sheet is the diagnosis + execution plan for the desktop
crew. Fold into the current facade/yard session BEFORE final upload if the
box is still up; otherwise next session, before any publish talk.

## How Highrise Worlds movement works (docs)

Source: create.highrise.game/learn/studio/create/environment/navmesh and
beginner-guide/lecture-six (fetched 2026-12-19).

- Characters (avatar) carry a **Nav Mesh Agent** by default. Tap/click-to-move
  pathfinds on a baked **NavMesh**; no navmesh under the tap point or under
  the avatar = no move. This is not physics walking — colliders alone do
  not make ground walkable.
- The basic template includes a **Nav Mesh Surface** component; you
  configure it and click **Bake**. Blue overlay = walkable.
- Docs, verbatim rule: "Changes in the scene layout require a re-bake of
  the NavMesh… Always rebake the NavMesh when adding or moving objects that
  affect navigation paths."
- Nav Mesh Obstacle = carve non-walkable; Modifier/Volume = area types.

## Ranked causes in OUR build

1. **NavMesh never rebaked after the build (prime suspect, ~70%).**
   Zero navmesh/bake mentions in any ec2-setup sheet, runsheet, or session
   report from Nov 23 → Dec 19. Since the template bake, we added: shell
   (Dec 6), lawn plane + walkway slabs over the template floor (Dec 17–18),
   491 YP_* yard pieces (Dec 19 overnight), 70% push to BuiltWorld 1278
   children. If the template NavMeshSurface collects colliders/meshes by
   layer, the baked mesh either (a) still describes the empty template room
   and our lawn/walkway slabs sit ABOVE it as un-baked obstacles the agent
   can't step onto (step height), or (b) a session's broad pass deactivated
   / moved the surface object. Spawn (20,0,3) is ON the walkway slab —
   if the walkway top is above the baked navmesh by more than agent step
   height, the agent spawns off-mesh and every tap fails: exactly LJ's
   symptom (spawns fine, walks nowhere).
2. **Bake collection settings exclude our pieces.** NavMeshSurface default
   collect = render meshes or physics colliders, layer mask may exclude
   BuiltWorld pieces' layer, or "Use Geometry" = colliders while our
   primitive pieces' colliders were stripped in some pass (facade sheets
   say "confirm no scripts/colliders" for new pieces). Either way a rebake
   with wrong settings reproduces the bug.
3. **Yard clutter carves the mesh into islands.** 1278 pieces: dirt-patch
   planes, tuft cylinders, edge stones, joints/cracks across the walkway,
   fallen branches. If bake treats every low collider as obstacle with
   agent radius ~0.3–0.5, the walkway corridor (now 2.4 wide, cluttered)
   can bake as disconnected islands — avatar trapped on its island.
4. **Spawn inside a collider / below slab top.** SpawnPoint y=0 while
   walkway slab top may be y>0.1; agent capsule intersecting slab edge =
   stuck. Check, cheap.
5. **Template floor deactivated / surface object renamed** during sectional
   rebuilds (Dec 6 shell rebuild wiped wiring; could have hit template
   objects). Gate 0 inventory settles it.
6. **Interior at +200 X outside bake bounds.** NavMeshSurface volume may
   only cover the template room (~40×30). Yard might bake, interior
   (x~220) not — matters for door/teleport later, not LJ's yard symptom.

## Gate 0 — readbacks on box (before any write, ~10 min)

Batchmode editor script, log all:
- Every NavMeshSurface in scene: object path, active, agent type, collect
  geometry mode, layer mask, default area, override tile/voxel, build
  height mesh on/off, navMeshData asset assigned? data bounds/size.
- Template floor/ground objects outside BuiltWorld: name, active, mesh,
  collider type, layer, top Y at (20,3).
- Walkway pieces at spawn: AisleWalkway / FrontWalkway_* top Y, collider
  present/type/layer. Lawn plane top Y + collider.
- SpawnPoint exact (20,0,3) confirm; any collider overlapping capsule
  r0.35 h1.8 at spawn (Physics.OverlapCapsule in editor).
- NavMesh.SamplePosition at spawn, porch front (20,0,22), street (20,0,-2),
  lawn corners (5,0,10)/(35,0,10): hit? distance? (Needs navmesh loaded
  in editor — if SamplePosition fails everywhere, data missing/stale:
  cause 1 confirmed.)
- Count BuiltWorld pieces with colliders by layer; count low pieces
  (top Y < 0.6) intersecting walkway corridor x18.8–21.2, z0–24.

## Fix sections (sectional, verify each)

### W1 — Rebake with correct collection (~15 min)
- Ensure ONE NavMeshSurface, on a scene-root object named `NavMeshSurface`
  (create if missing/deactivated — deactivate-not-delete the old).
- Settings: Agent Type = default humanoid (match avatar agent); Collect
  Objects = All; Use Geometry = Physics Colliders IF Gate 0 shows floor/
  walkway/lawn have colliders, else Render Meshes; Layer Mask = everything
  EXCEPT sky/backdrop/moon/storm layers if separable — if not separable,
  first strip colliders from sky/moon/storm/neighbour backdrop pieces
  (they must never carve or become walkable).
- Bake. Log navmesh bounds + triangle count. SamplePosition gates:
  spawn/porch/street/lawn corners all hit ≤0.5. CalculatePath
  spawn→porch and spawn→street: PathComplete.
- If bake volume excludes interior +200 X: extend surface volume/position
  to cover x0–245 or add second surface for interior; rebake; sample
  interior (220,0,15).

### W2 — De-clutter the agent corridor (~10 min, only if W1 path incomplete)
- Remove/disable colliders (keep meshes) on purely decorative low pieces:
  YP_DirtPatch_*, YP_LeafPile_*, YP_Crack_*, YP_Joint_*, LawnTuft_*,
  YP_DeadTuft_*, edge stones inside corridor. Decorative = never blocks.
- Keep colliders: house walls, porch, trees trunks, fence, signs posts.
- Rebake, re-run path gates. Rollback = re-enable colliders (log list).

### W3 — Spawn/step sanity (~5 min)
- SpawnPoint y = walkway top + 0.05 if Gate 0 shows intersection; keep
  (20,·,3) XZ. Agent step height vs porch steps: porch floor top 0.6
  (PorchFloor y0.35+0.25) — if no step pieces, add two invisible step
  slabs (collider, no renderer) walkway→porch so path completes; or
  NavMeshLink. Only if path gate fails at porch.

### W4 — Play verification (~10 min)
- Unity Play: preview character at spawn; click/tap ground points porch,
  street, lawn left/right — character must path and arrive (judge by
  character location, per standing rule; preview click-to-move was dead
  Nov 23 in editor — if still dead, rely on CalculatePath gates +
  LJ in-app check after private upload, and say so plainly).
- Private upload (guard world 6b1a1dc49e1d7fd48f621a9d, Not Now only),
  LJ taps around yard = final verdict. Screenshot rule applies.

## Rollback
Scene backup before W1 (named .pre-walkfix). NavMeshData asset copy.
Collider-disable list logged; inverse = re-enable. Surface settings logged
before change. Deactivate-not-delete throughout.

## Estimate
Gate 0 ~10m + W1 ~15m + W2 ~10m (if needed) + W3 ~5m + W4/upload ~15m
= **~40–55 desktop minutes**. Fold into current session before final
upload to avoid a second box start; rebake AFTER yard tree-move/camera
sections (layout changes invalidate bake — bake LAST, right before upload).
