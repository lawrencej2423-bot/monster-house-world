# Upload retry — exact proven route only (2026-12-19 iteration 2)

Scene is saved on stopped EC2 `i-05a00e41468f1f56b`. Only the private
upload is pending. Target existing private draft **Monster House**,
world `6b1a1dc49e1d7fd48f621a9d`. NEVER Create Portal / Release /
Publish. "Upload Successful" → **"Not Now" only**.

## Diagnosis: proven vs today's deviations

Proven successes — 2026-12-18 22:11 upload-only fallback,
2026-12-19 02:22 overnight, 11:54 intermediate, 12:39 final — all
share: GUI Unity in interactive console session (autologon + reboot),
`UploadFallback.cs` InitializeOnLoad dropped **before** reboot,
one-shot sentinel, 30 s settle, upload window's **own** `OnUpload()`,
guard `_worldId == 6b1a1dc49e1d7fd48f621a9d`, status log written,
native dialog dismissed via UI Automation / BM_CLICK, cleanup verified,
EC2 stopped/verified.

Today's failures deviate exactly where prior runs already proved
failure:

1. **Batchmode `UIWorldUpload.OnUpload()` → PublishWorld
   NullReferenceException.** Already proven dead 2026-12-18 evening
   (`_selectedWorld` null / `_worlds` 0) and in the fallback sheet:
   "Do not retry: direct PublishWorld API (NullReferenceException)".
   Scene open + entries set + exact world match does not fix it —
   batchmode/session 0 lacks the interactive console session the
   upload window needs. **Never retry batchmode upload.**
2. **GUI autologon Unity idle, no log/status, 3×.** In proven runs the
   script writes status immediately (window open / guard / invoking).
   No status file at all means the script never fired — one of:
   sentinel `.done` left over from a prior run (script returns
   silently), script not present/compiled before reboot, compile
   error in another editor script blocking InitializeOnLoad, launch
   task not interactive (`/IT` missing / Limited) so Unity ran in
   session 0, `C:\MonsterHouse\logs` missing (broke the 11:54 upload
   script exactly this way), Unity administrator dialog blocking GUI
   launch, or project lock held by a stuck Unity. Retrying the same
   launch 3× without checking these is the deviation — proven runs
   verified each preflight item before reboot.

## Preflight (SSM, before any reboot — all must pass)

1. Start EC2 (stored-login route only; never ask LJ sign-in).
2. Kill all `Unity.exe`; confirm none remains (project lock free).
3. Confirm scene saved: `Room.unity` mtime is iteration-2 session;
   do not re-edit scene in this retry.
4. `mkdir C:\MonsterHouse\logs` (missing logs dir broke 11:54).
5. Delete stale sentinel/status/armed files:
   `C:\MonsterHouse\upload-fallback.done`, status txt, any armed
   file. Verify absent — a leftover sentinel silently no-ops.
6. Remove leftover editor scripts from build sections (MH70 etc.);
   only `Assets\Editor\UploadFallback.cs` may be added. A compile
   error anywhere blocks InitializeOnLoad with no status log.
7. Drop `UploadFallback.cs` (v4 shape below) **before** reboot.
8. Administrator password from SSM
   `/EC2Rescue/Passwords/i-05a00e41468f1f56b`, latest version,
   decryption, on-box only, never output/log/report. Never
   `/MonsterHouse/AdminPassword` (dead).
9. Autologon Winlogon: `AutoAdminLogon=1`,
   `DefaultUserName=Administrator`, `DefaultPassword=<SSM value>`.
10. Scheduled task `MH-UploadFallback`: At logon (Administrator),
    **Run only when user is logged on (`/IT`)**, highest privileges,
    action GUI Unity (NO `-batchmode`, NO `-nographics`):
    `Unity.exe -projectPath "C:\Users\Administrator\Documents\Highrise Studio\Projects\MonsterHouse" -logFile C:\MonsterHouse\logs\upload-fallback.log`
    Resolve exact Unity 6000.0.67f1 exe path on-box; do not guess.

Checkpoint A: report preflight 1–10 verified before reboot. Any item
unverifiable → abort, cleanup, stop EC2, report exact item.

## Execute (proven sequence, no new methods)

11. Reboot instance. Autologon creates console session; task launches
    GUI Unity; script fires on load after 30 s settle.
12. Watch `C:\MonsterHouse\logs\upload-fallback.log` + status txt via
    SSM. Expected, in order: project opens → status "upload window
    open" → guard `_worldId = 6b1a1dc49e1d7fd48f621a9d` / Monster
    House → `STATUS UPLOAD_INVOKED <UTC>` → dependencies/validator →
    "Upload Successful" → dismiss with **"Not Now" only** via UI
    Automation / BM_CLICK on the native dialog (proven 12:39).
    Synthetic IMGUI clicks do not register — never use them.
13. Timeouts: no status file within **10 min** of reboot → script
    never fired; do NOT relaunch blind. Abort to cleanup, report
    log tail + which preflight item failed on recheck (sentinel,
    task `/IT`, compile errors in log, admin dialog, lock).
    Upload invoked but no success within **20 min** and log not
    growing → hung; abort, cleanup, report log tail. Log growing =
    wait, check growth not elapsed time (~22 MB uploads took
    15–26 min with slips).
14. Validator flags oversized textures → STOP, report exact items;
    do not improvise fixes in upload retry.
15. Guard mismatch (world id/name not exact) → abort before
    OnUpload; never upload to a different/new world. Highrise
    sign-in inside Unity dropped → STOP, report; stored-login rule,
    vault cannot fill Unity dialog, never ask LJ.

Checkpoint B: report Upload Successful + size + guard readback
immediately when observed, before cleanup.

## Script shape (v4, guard `_worldId`)

As `UPLOAD_FALLBACK_2026-12-18.md`, with v4 guard: read window field
`_worldId`, require exact `6b1a1dc49e1d7fd48f621a9d` before invoking;
write status lines window-open / guard / `STATUS UPLOAD_INVOKED`
with UTC timestamp to `C:\MonsterHouse\logs\upload-fallback-status.txt`;
sentinel `.done` written at invoke; 30 s settle via
EditorApplication.update timestamps; `EditorWindow.GetWindow(t)`,
Show/Focus, invoke window's own `OnUpload()` by reflection. Nothing
else — no PublishWorld direct call, no batchmode entry point.

## Cleanup + stop (mandatory, verify each, success or abort)

- Kill Unity; confirm none remains.
- Delete `UploadFallback.cs` + `.meta`, sentinel, status, armed file.
- Unregister `MH-UploadFallback`; verify absent. MH tasks = 0.
- Autologon off: `AutoAdminLogon=0`, delete `DefaultPassword`;
  verify `HasDefaultPassword=False` by readback.
- No temp admin accounts; NLA unchanged.
- Stop EC2, verify **Stopped** in console. Never idle.
- Report: result/size or exact failure + log tail, guard readback,
  cleanup verifications, stopped-verified time, any deviation.

## Never retry (proven dead)

Batchmode OnUpload / direct PublishWorld API (NullReference),
interactive RDP logon, synthetic IMGUI clicks, blind GUI relaunch
without preflight recheck, wrong AWS root/IAM sign-in page.
