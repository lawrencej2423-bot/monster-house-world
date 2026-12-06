# CREDIT CHECK — EC2 "Monster House Studio" (local records only)

Checked: 2026-12-06 (no browser, no AWS login — figures are from `~/MEMORY.md`
and this `ec2-setup/` folder only, so treat the balance as an estimate, not a live console read).

## Last known figures

- Instance: **i-05a00e41468f1f56b**, m7i-flex.large, us-east-2c, Windows Server 2022,
  100 GiB gp3, running since 2026-11-22 19:29 PST.
- Rate on record: **$0.18316/hr** from credit = **$4.40/day** compute alone.
- Credits at creation (2026-11-22): $100.
- Verified in console 2026-11-24: **$114.03 remaining**, 181 days remaining.
- AWS email 2026-12-05 (~19:51 PST): **$59 remaining**.
- Drop Nov 24 → Dec 5: ~$55.03 in ~11 days = **~$5.00/day observed burn**
  (compute $4.40/day + storage/other) — matches the box running continuously.
  Stop-when-idle was the standing rule and was not followed; that gap is what cost the ~$55.

## Estimated runway as of 2026-12-06

- ~1 day of burn since the Dec 5 reading: **~$54 remaining (range ~$52–$55)**.
- At ~$4.40–$5.00/day: **~11–12 days of continuous running left (~286–298 hrs)**.
- Estimated run-out if left running non-stop: **around Dec 17–18, 2026**.
- Free plan otherwise expires May 23, 2027, or when credits run out, whichever is first;
  when credits run out the plan ends, projects are paused, and content is deleted
  90 days after expiry (per MEMORY.md).
- Possible offset on record: up to $80 in extra credits for completing 6 AWS
  activities by May 23, 2027 — not counted in the runway above (not earned yet).

## Is stopping the box after publish urgent?

- **Not urgent for the publish run itself:** the run is hours of work at $0.18/hr —
  there is ample credit to finish door revert → facade photo → Upload → Publish today.
- **Yes, urgent right after publish:** every idle day left running burns ~$5 of a
  ~$54 balance. If the box is forgotten again, credits exhaust around Dec 17–18 and
  the free plan ends with the project paused. Stopping does not delete anything —
  files stay on disk; only storage still accrues while stopped (much smaller burn).
- Standing close-out step (already in `POST_SIGNIN_ORDER_2026-12-05.md`, Step 7):
  **stop the EC2 instance when idle, immediately after publish/close-out.**
- Decision status: LJ's stop-vs-leave-running call was still pending as of the
  Dec 5 widget (no tap recorded); the publish run proceeded with the box running.
