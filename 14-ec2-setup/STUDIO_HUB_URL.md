# Highrise Studio Hub — Direct Windows Installer URL

## Direct URL (verbatim, resolved from an official Highrise link)

```
https://d4v5j9dz6t9fz.cloudfront.net/unity-builds/com.pz.studio.windows/127/StudioHubInstaller.exe
```

File: `StudioHubInstaller.exe`, hosted on Highrise's CloudFront CDN (`d4v5j9dz6t9fz.cloudfront.net`).

## Evidence

- Official Highrise Create Forum post **"Studio Hub 0.5.2"** (June 13, 2024) —
  https://createforum.highrise.game/t/studio-hub-0-5-2/1469
  - Its "Download links: Windows" link points at the CloudFront domain above.
  - Resolving that link produced the full URL verbatim:
    `https://d4v5j9dz6t9fz.cloudfront.net/unity-builds/com.pz.studio.windows/127/StudioHubInstaller.exe`
  - The fetch of that URL returned HTTP 200 with an empty text body — consistent with a binary `.exe` download rather than a web page.
- The earlier official post **"Highrise Studio Hub 0.3.0"** (March 20, 2024) —
  https://createforum.highrise.game/t/highrise-studio-hub-0-3-0/887 — uses the same
  CloudFront domain for its Windows/Mac download links, confirming this CDN is
  Highrise's official distribution channel for Studio Hub installers.
- Highrise's official beginner course (Lecture 2: Installing Tools) only ever links
  to the download *page* (https://create.highrise.game/highrise-studio), never to a
  file directly.

## Caveats — read before relying on this

1. **The live download page does not expose a file URL in its fetched text.**
   https://create.highrise.game/highrise-studio is JavaScript-rendered; the
   download button's target is not present as a readable href in the page text,
   so the exact build the page serves *today* could not be read directly.
2. **The `127` in the path is a build number** tied to the newest official forum
   post I could resolve (Studio Hub 0.5.2 era, June 2024). The current page may
   serve a higher build number at the same path pattern — I did **not** guess or
   construct any other build number; the URL above is the only one actually
   resolved from a real Highrise link.
3. **The Hub self-updates.** Per Highrise's official Notion doc ("Rosie: the AI
   agent for Highrise Studio"), "Studio Hub should prompt you to update if your
   version is not the latest" — so installing from the URL above should offer the
   latest version after first launch, even if the installer itself is an older build.

## Bottom line

- A real, official direct installer URL exists and is recorded above — it is not
  JS-only. But it is proven for the 0.5.2-era build (build 127), not confirmed as
  the exact build the live download page serves today.
- Researched 2026-11-22.
