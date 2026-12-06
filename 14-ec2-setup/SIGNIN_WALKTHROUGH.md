# Monster House — Your One-Time Sign-In Session

Everything on the Windows machine ("Monster House Studio") is already installed and loaded with the world. You only do this once. Your part is the sign-ins and the final clicks — nobody else can type your passwords.

You need: your iPhone, the **monster-house-studio.pem** key file (it downloaded when the machine was set up — don't delete it), and about 15–20 minutes.

## Part 1 — Get the Windows password

1. On your phone's browser, open the AWS console and go to **EC2 → Instances**.
2. Tap the instance named **Monster House Studio**.
3. Tap **Actions → Security → Get Windows password**.
4. Upload the **monster-house-studio.pem** file when it asks for the key.
5. Tap **Decrypt password** and copy the password it shows — you'll paste it in the next part.

## Part 2 — Connect from your phone

6. Open the **Microsoft Windows App** on your iPhone.
7. Add a new PC with the address **3.20.221.183**.
8. Set the user name to **Administrator**.
9. Paste the password from step 5 and connect.
10. If a certificate warning pops up, tap **Continue** — that's normal for a brand-new machine.

You're now looking at the Windows desktop.

## Part 3 — Open the project

11. Open **Unity Hub** from the desktop or Start menu.
12. Sign in with your **Unity account** (lawrence.j2423@gmail.com) — this also turns on your free Unity Personal license.
13. In Unity Hub, open the **Monster House** project that's already on the machine.
14. Wait for Unity to finish loading the project — the first open can take a few minutes.

## Part 4 — Sign in to Highrise

15. Inside Unity, find the **Highrise** sign-in (Studio menu / top corner of the editor).
16. Sign in as **LJAAYY** with your own Highrise password.
17. Check that the editor now shows you as signed in before moving on.

## Part 5 — Play test

18. Press **Play** at the top of the Unity window.
19. Look at the **Builder log** — it should finish with **0 errors**.
20. Take a quick look around the yard and house to make sure it looks right.
21. Press **Play** again (or Stop) to exit Play mode.

## Part 6 — Upload

22. Click **Upload** in the top-right of the Unity window.
23. Name the world when it asks.
24. Click **Upload World** and wait for it to finish — don't close Unity while it uploads.

## Part 7 — Publish

25. Go to the **Creator Portal** (create.highrise.game) in a browser.
26. Open **Builds**, find the build you just uploaded, and click **Release → Publish**.
27. Agree to the terms when it asks — that one's yours to accept personally.

Done — the world is live. Come into it in-game and take a look.

## If anything errors

- **Password decrypt fails:** the .pem file doesn't match — tell Jett which file you uploaded.
- **Unity asks for a license:** make sure you completed step 12 (Unity Hub sign-in) first.
- **Builder log shows errors:** don't upload — screenshot the log and send it to Jett with the exact error text.
- **Upload button missing or greyed out:** you're probably not signed in to Highrise — redo Part 4.
- **Anything else:** stop where you are, screenshot it, and tell Jett what the screen says word for word. Don't guess-tap through errors.
