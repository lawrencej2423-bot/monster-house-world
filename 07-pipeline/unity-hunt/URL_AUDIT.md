# Finisher Workflow — External URL / Download / Install Audit

- **Scope audited:** `repo/.github/workflows/finisher.yml` (read in full) + the only script it calls, `repo/12-finisher/convert_placements.py`. The companion doc `repo/12-finisher/FINISHER_RUNBOOK.md` was also swept because the workflow header points readers to it for its URLs.
- **Checked:** 2026-11-22 ~18:13 PST (23 Nov 2026 02:13 UTC), `curl -I` with a browser-like User-Agent (Chrome 131 / Windows), plus GitHub API / release-page checks for action tags.
- **Method note:** `HTTP/1.1 200 Connection Established` lines in raw output are the proxy CONNECT, not the origin status; statuses below are the origin's actual response.

## Headline finding

**One NEW dead link — and it's not in the workflow, it's in the runbook.**
`FINISHER_RUNBOOK.md` §1 step 1 (line 49) still tells the reader to download Unity Hub from the OLD dead URL `https://public-cdn.cloud.unity3d.com/hub/prod/UnityHubSetup-x64.exe` — verified **404** in this audit. The workflow itself was already fixed to `UnityHubSetup-x64.exe`, but anyone (human or a future AI) following the runbook would hit the same dead link that killed finisher runs #1–#3. **Fix: change runbook line 49 to the `-x64.exe` URL (see table).**

Everything actually executed by `finisher.yml` checks out LIVE. No other dead links found.

## A. Items executed by finisher.yml

| # | Item (location in finisher.yml) | Type | Check result | Status | Fix if dead |
|---|----------------------------------|------|--------------|--------|-------------|
| 1 | `https://public-cdn.cloud.unity3d.com/hub/prod/UnityHubSetup-x64.exe` — "Download Unity Hub" step, line 105 (also header comment line 29) | Direct download via `Invoke-WebRequest` | HTTP 200, `Content-Type: application/x-msdos-program`, Server: AmazonS3, Last-Modified 06 Nov 2026 | **LIVE** (already fixed before this audit) | — |
| 2 | `actions/checkout@v4` — line 76 | GitHub Action | Repo HTTP 200; GitHub API `git/refs/tags/v4` resolves (sha `11d5960a…`); release page `/releases/tag/v4` HTTP 200 | **LIVE** | — |
| 3 | `actions/upload-artifact@v4` — line 191 | GitHub Action | Repo HTTP 200; `/tree/v4` HTTP 200; `/releases/tag/v4` HTTP 200 (the API tag-ref call itself hit GitHub's unauthenticated rate limit, so the tag was confirmed via the web pages instead) | **LIVE** | — |
| 4 | Unity Editor 2022.3.30f1 install — lines 124–141, via `"Unity Hub.exe" -- --headless install --version 2022.3.30f1 [--changeset <input>]` | Indirect download (Hub fetches the editor from Unity's CDN internally; **no editor/archive URL exists anywhere in the workflow to check**) | No discrete URL present, so nothing to curl. Two known non-link risks stand as documented in the workflow itself: (a) `unity_changeset` input defaults to empty — if the installed Hub version requires a changeset, this step can stall/fail; (b) editor license activation needs a Unity sign-in, which CI deliberately does not have | **UNVERIFIED** (by design — no URL) | If a future run fails here, pin the confirmed 2022.3.30f1 changeset into the dispatch input; the license wall has no URL fix |
| 5 | `${{ inputs.studio_hub_installer_url }}` — "Try Studio Hub install" step, lines 149–158 | User-supplied URL at dispatch time; step skipped entirely when empty, `continue-on-error: true` | No URL exists in the repo to audit — nothing is downloaded unless a human pastes one in | **UNVERIFIED** (by design — input-driven) | None possible in advance; whoever supplies a URL should curl-check it first |
| 6 | `https://create.highrise.game/highrise-studio` — referenced in input description (line 56) and the manual-step stub (line 208); **not** downloaded by the workflow | Reference / human step | HTTP 200, `Content-Type: text/html` (Next.js / Cloudflare) | **LIVE** | — |
| 7 | `python` + `12-finisher/convert_placements.py` — Step 1, lines 84–98 | Local script, preinstalled interpreter | Script imports only stdlib (`argparse`, `json`, `sys`, `pathlib`) — no URLs, no network calls, no subprocess | **LIVE** (nothing external) | — |
| 8 | `shell: pwsh` (all run steps), `runs-on: windows-latest` | Runner-provided | No download/install step in the workflow; provided by the GitHub runner image | **UNVERIFIED** (runner image, not a URL) | — |

**Not present in finisher.yml** (searched explicitly): no `winget`, no `choco`, no `curl`/`wget`, no Unity editor archive links, no Highrise Studio Hub direct installer link, no `setup-*` actions. The only `Invoke-WebRequest` calls are items 1 and 5 above.

## B. URLs in FINISHER_RUNBOOK.md (12-finisher/, companion doc)

| # | Item (runbook location) | Check result | Status | Fix if dead |
|---|--------------------------|--------------|--------|-------------|
| 9 | `https://public-cdn.cloud.unity3d.com/hub/prod/UnityHubSetup-x64.exe` — §1 step 1, **line 49**, labelled "[VERIFIED — Unity's official CDN URL]" | **HTTP 404**, Server: AmazonS3, `Content-Type: application/xml` | **DEAD** | Replace with `https://public-cdn.cloud.unity3d.com/hub/prod/UnityHubSetup-x64.exe` (item 1, verified 200) and drop/correct the "[VERIFIED]" label. **This is the one fix this audit asks for.** Anyone following the runbook instead of the workflow re-hits the dead link. |
| 10 | `https://github.com/lawrencej2423-bot/monster-house-world` — line 4 | HTTP 200 | **LIVE** | — |
| 11 | `https://create.highrise.game/highrise-studio` — §2 step 1 (line 82) and Sources | HTTP 200 (same check as item 6) | **LIVE** | — |
| 12 | `https://liveops-create.highrise.game/learn/studio/basics/getting-started` — Sources | HTTP 200, `text/html` | **LIVE** | — |
| 13 | `https://create.highrise.game/learn/studio/create/beginner-guide/lecture-two` — Sources | HTTP 200, `text/html` | **LIVE** | — |
| 14 | `https://production-create.highrise.game/learn/studio/basics/build-with-an-ai-agent` — Sources | HTTP 200, `text/html` | **LIVE** | — |
| 15 | `https://docs.unity.cn/2019.1/Documentation/Manual/GettingStartedHubAdvancedConsiderations.html` — Sources | HTTP 200, `text/html` | **LIVE** | — |
| 16 | `https://vcc.docs.vrchat.com/vpm/cli/` — Sources | HTTP 200, `text/html` | **LIVE** | — |

## Bottom line for the next finisher run

- Nothing the workflow itself downloads or references is dead: Unity Hub `-x64.exe` installer 200, both `@v4` actions resolve, Highrise Studio page 200.
- The single landmine left is documentation, not code: **runbook line 49's old `UnityHubSetup.exe` URL (404)** — fix it to the `-x64.exe` URL before anyone follows the runbook by hand.
- Remaining run risks are not link problems and can't be fixed with a URL swap: the empty-by-default Unity changeset input, the Unity license/sign-in wall on a CI runner, and the Studio Hub install being an unverified, input-only experiment.
