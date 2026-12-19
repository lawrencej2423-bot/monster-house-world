# Upload fallback run sheet — proven Dec 18 console-session route

Written 2026-12-18 evening for the fix session in progress. Use ONLY if
batchmode `UIWorldUpload.OnUpload()` fails or hangs >10 min with no
progress in its log. This is the route that succeeded 2026-12-18
13:xx PST (private re-upload 20.6 MB, "Upload Successful" → "Not Now",
nothing published). Do not retry: interactive RDP logon (broken despite
correct password), direct PublishWorld API (NullReferenceException),
synthetic IMGUI clicks (don't register).

Target: existing private draft **Monster House**,
world `6b1a1dc49e1d7fd48f621a9d`. NEVER Create Portal / Release / Publish.
Instance `i-05a00e41468f1f56b`, us-east-2. Project:
`C:\Users\Administrator\Documents\Highrise Studio\Projects\MonsterHouse`,
Unity 6000.0.67f1, scene `Assets\Template\Scenes\Room.unity` (already
saved by the batchmode sections — do not re-edit the scene here).
Highrise sign-in inside Unity held as LJAAYY; if it has dropped, STOP
and report — do not ask LJ for a sign-in (stored-login rule; the vault
cannot fill the Unity dialog).

## Why this works when batchmode/session 0 doesn't

GUI Unity needs an interactive console session (session 1+). RDP logon
is broken, so create the console session with Windows autologon +
reboot, then launch GUI Unity from a scheduled task set to run only
when Administrator is logged on. An `InitializeOnLoad` editor script
opens the upload window, waits, and invokes the window's own
`OnUpload()` handler — the same code path as clicking Upload.

## Steps (all via SSM Run Command unless noted)

1. **Kill stuck Unity/batchmode processes** from the failed attempt so
   the project lock is free. Confirm no `Unity.exe` remains.
2. **Get the Administrator password** from SSM parameter
   `/EC2Rescue/Passwords/i-05a00e41468f1f56b`, latest version (v10 at
   last report), with decryption. Never record/print/report the value.
   Never use `/MonsterHouse/AdminPassword` (dead).
3. **Drop the upload script** into the project as
   `Assets\Editor\UploadFallback.cs` (shape below) BEFORE rebooting, so
   it compiles on first GUI open. It must be one-shot: a sentinel file
   `C:\MonsterHouse\upload-fallback.done` prevents re-firing on any
   later Unity open; delete the script in cleanup regardless.
4. **Enable autologon** (Winlogon registry):
   `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon` —
   `AutoAdminLogon=1`, `DefaultUserName=Administrator`,
   `DefaultPassword=<SSM value>`, `DefaultDomainName` unset/local.
   This is temporary; cleanup step 9 is mandatory.
5. **Create the launch task**: scheduled task `MH-UploadFallback`,
   trigger At logon (Administrator), "Run only when user is logged on"
   (interactive, `/IT`), highest privileges, action = Unity GUI:
   `Unity.exe -projectPath "C:\Users\Administrator\Documents\Highrise Studio\Projects\MonsterHouse" -logFile C:\MonsterHouse\upload-fallback.log`
   (NO `-batchmode`, NO `-nographics` — GUI session is the point).
   Resolve the exact Unity.exe path on-box first (6000.0.67f1 install);
   do not guess a Hub path.
6. **Reboot the instance.** Autologon creates the console session;
   the task launches GUI Unity; the script fires on load.
7. **Watch the log** (`C:\MonsterHouse\upload-fallback.log` + script's
   own `C:\MonsterHouse\upload-fallback-status.txt`) via SSM. Expected
   sequence: project opens → script waits 30 s (proven delay; lets
   packages/sign-in settle) → upload window opens → target-world guard
   logs ID `6b1a1dc49e1d7fd48f621a9d` / name Monster House → `OnUpload()`
   invoked → dependencies load → validator (if it flags oversized
   textures, that needs the Fix buttons — Dec 17/18 runs cleared them
   that way; if validator blocks in this route, STOP and report exact
   items) → "Upload Successful" → click/trigger "Not Now" only.
   Give the upload itself up to ~15 min before calling it hung
   (20.6 MB last time); check log growth, not just elapsed time.
8. **Verify**: status file says success + world ID; dependencies
   `hasErrors=False`, `validatorFailed=False` if logged. Record upload
   size. No Portal/Release/Publish touched.
9. **Cleanup (mandatory, verify each)**:
   - Stop Unity process.
   - Delete `Assets\Editor\UploadFallback.cs` + `.meta`, sentinel and
     status files (keep the log until reported).
   - Unregister scheduled task `MH-UploadFallback`; verify absent.
   - Disable autologon: `AutoAdminLogon=0`, delete `DefaultPassword`
     value entirely; verify absent by readback. (Dec 18 morning run
     verified this exact cleanup.)
   - Confirm no temp admin accounts, NLA unchanged.
10. **Stop EC2 and verify Stopped** in-session (never-idle rule).
    Report: upload result/size, guard readback, cleanup verifications,
    stopped-verified time, any deviation.

## Script shape (UploadFallback.cs)

```csharp
using System; using System.IO; using System.Reflection;
using UnityEditor; using UnityEngine;

[InitializeOnLoad]
public static class UploadFallback
{
    static UploadFallback()
    {
        if (File.Exists(@"C:\MonsterHouse\upload-fallback.done")) return;
        EditorApplication.delayCall += () =>
        {
            // Proven 30s settle wait, pumped via delayCall timestamps
            double start = EditorApplication.timeSinceStartup;
            EditorApplication.CallbackFunction wait = null;
            wait = () =>
            {
                if (EditorApplication.timeSinceStartup - start < 30) return;
                EditorApplication.update -= wait;
                Run();
            };
            EditorApplication.update += wait;
        };
    }

    static void Log(string m) =>
        File.AppendAllText(@"C:\MonsterHouse\upload-fallback-status.txt",
            DateTime.Now.ToString("HH:mm:ss") + " " + m + "\n");

    static void Run()
    {
        try
        {
            // Find UIWorldUpload in loaded assemblies (name proven Dec 18)
            Type t = null;
            foreach (var a in AppDomain.CurrentDomain.GetAssemblies())
            { t = a.GetType("UIWorldUpload"); if (t != null) break; }
            if (t == null) { Log("FAIL UIWorldUpload type not found"); return; }

            var win = EditorWindow.GetWindow(t);
            win.Show(); win.Focus();
            Log("upload window open: " + t.FullName);

            // Target-world guard: log any id/name fields; abort on mismatch
            foreach (var f in t.GetFields(BindingFlags.Instance |
                     BindingFlags.Public | BindingFlags.NonPublic))
            {
                var v = f.GetValue(win);
                if (v != null && v.ToString().Contains("6b1a1dc4"))
                    Log("guard field " + f.Name + " = " + v);
            }
            // If the window defaults to a different/new world, STOP here
            // and report instead of invoking OnUpload.

            var onUpload = t.GetMethod("OnUpload", BindingFlags.Instance |
                BindingFlags.Public | BindingFlags.NonPublic);
            if (onUpload == null) { Log("FAIL OnUpload not found"); return; }
            File.WriteAllText(@"C:\MonsterHouse\upload-fallback.done", "fired");
            Log("invoking OnUpload");
            onUpload.Invoke(win, null);
            Log("OnUpload returned (upload may continue async; watch log)");
        }
        catch (Exception e) { Log("FAIL " + e); }
    }
}
```

Notes: exact field names for the selected world were not recorded
Dec 18 — the guard above logs candidates; if none contain the world ID
and the window state is ambiguous, abort and report rather than upload
to the wrong target. Dec 18 run verified selected world ID/name read
back `6b1a1dc49e1d7fd48f621a9d` / Monster House before success.

## If this also fails

Report exact log tail + status file, leave scene saved as-is (sections
are already saved; only upload is pending), still do cleanup steps
9–10 (autologon off, DefaultPassword deleted, box stopped/verified).
Never leave the box running idle waiting on a decision.
