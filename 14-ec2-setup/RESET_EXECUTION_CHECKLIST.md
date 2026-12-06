# RESET EXECUTION CHECKLIST — EC2Rescue `ResetAccess` on i-05a00e41468f1f56b

Prep only (prepared 2026-12-05). No AWS access was used to make this file, and no
password value appears in it. Sources: `PASSWORD_RECOVERY.md` (this folder) and
`~/memory/2026-11-23.md`.

Instance: **i-05a00e41468f1f56b** ("Monster House Studio"), Windows Server 2022,
us-east-2, public IPv4 **3.20.221.183** (unchanged by this route). Instance role:
**MonsterHouseSSMRole**.

---

## 1. Was Route A already run on 2026-11-23? Is the IAM policy already attached?

**Yes to both, per the local record.** Exact line, `~/memory/2026-11-23.md` line 231:

> "Route A execution: inline policy `EC2RescueResetAccess` (copied verbatim from the AWS EC2Rescue SSM doc, default-KMS variant) attached to MonsterHouseSSMRole. ResetAccess ran successfully TWICE; output said the new Administrator password was encrypted and saved in Parameter Store. Actual parameter name is `/EC2Rescue/Passwords/i-05a00e41468f1f56b` (plural "Passwords" — the singular form in early instructions was wrong). Password value never recorded."

Supporting lines from the same day's log:

- Line 230: "Research (`ec2-setup/PASSWORD_RECOVERY.md`) identified a better primary route: Run Command document `AWSSupport-RunEC2RescueForWindowsTool` with `Command=ResetAccess` — online reset of the built-in Administrator on the same instance, no stop/reboot/AMI/new instance, IP 3.20.221.183 unchanged."
- Line 229 (what was NOT run): "AWSSupport-ResetAccess automation was NOT executed: the console worker stopped after reading its description." — Do not confuse the Automation runbook (Route B, replacement instance) with Route A (Run Command document). Only Route A is this checklist.

**Caveats for the operator:**

- The record proves the policy was attached on 2026-11-23. It does **not** prove it is
  still attached today — nobody has checked IAM since. Step 1 below verifies before
  re-adding anything; if `EC2RescueResetAccess` is already listed on the role, do not
  add a duplicate.
- Later the same day the password was changed again by an on-box generated value,
  stored at the same plural parameter path, "now version 3, updated 15:53:10 GMT"
  (line 249). That v3 value is the one rejected on 2026-11-24 (×2 typed) and
  2026-11-26 (×2 fill) — which is why this reset is being run again.

## 2. Where the NEW password lands — singular vs plural

The records conflict, and both spellings must be checked:

- **AWS docs, via `PASSWORD_RECOVERY.md`:** the password "is stored as a SecureString
  in Parameter Store at `/EC2Rescue/Password/<INSTANCE_ID>`" (**singular** "Password"),
  encrypted with the default KMS key (alias/aws/ssm). The same doc warns that its own
  policy example's resource ARN uses the **plural** `EC2Rescue/Passwords` — "copy
  exactly, don't 'fix' it from memory."
- **This instance's actual 2026-11-23 experience, `~/memory/2026-11-23.md` line 231:**
  "Actual parameter name is `/EC2Rescue/Passwords/i-05a00e41468f1f56b` (plural
  "Passwords" — the singular form in early instructions was wrong)."

**Resolution:** on this instance, the plural path
`/EC2Rescue/Passwords/i-05a00e41468f1f56b` is the proven, existing parameter (currently
v3). The doc's singular path `/EC2Rescue/Password/i-05a00e41468f1f56b` may be where a
fresh run writes, or the run may update the plural one — the records do not settle
which a new run will do.

**If unsure at execution time, check in this order:**

1. Follow the Parameter Store link in the Run Command output — that is authoritative
   for that run.
2. In Parameter Store, search the prefix `EC2Rescue` and open **both**
   `/EC2Rescue/Password/i-05a00e41468f1f56b` and
   `/EC2Rescue/Passwords/i-05a00e41468f1f56b`.
3. The correct one is the one whose **last-modified time matches this run** (and, for
   the plural path, a version higher than v3). An unchanged timestamp means that path
   was not written by this run — do not use a stale value.

## 3. Ordered steps for the console operator

0. **Log everything out first (LJ's instruction, 2026-12-05):** end any open Fleet
   Manager / Session Manager sessions to the instance and sign the instance's Windows
   session out, so the reset starts from a fully logged-out box. The reset itself
   needs no one logged in — it runs over SSM.
1. **Verify the IAM policy:** IAM console → Roles → **MonsterHouseSSMRole** → check
   for the inline policy **`EC2RescueResetAccess`**. If present, go to step 2. If
   missing, re-add it as an inline policy, copied **verbatim** from the AWS EC2Rescue
   SSM doc (default-KMS variant) — do not retype or "fix" the singular/plural spelling
   in it. Then **wait a few minutes** before running the reset (doc's instruction).
2. **Run the reset:** Systems Manager → **Run Command** → **Run a command** → document
   **`AWSSupport-RunEC2RescueForWindowsTool`** → parameters: **Command = `ResetAccess`**,
   **Parameters = leave empty** (default KMS key alias/aws/ssm) → target instance
   **i-05a00e41468f1f56b** manually → **Run**.
   (CLI equivalent from `PASSWORD_RECOVERY.md`:
   `aws ssm send-command --instance-ids "i-05a00e41468f1f56b" --document-name "AWSSupport-RunEC2RescueForWindowsTool" --parameters "Command=ResetAccess"`)
3. **Wait for Success.** No stop, no reboot, IP stays 3.20.221.183. If the command
   fails on a Parameter Store write permission, the policy in step 1 is the suspect —
   re-check it against the live doc page before retrying.
4. **Read the new password:** Parameter Store, using the checks in §2 above (output
   link first; both spellings; newest timestamp wins) → **Show value**.
5. **Sign in:** Fleet Manager → Remote Desktop → user **Administrator** → enter the
   new value **only** into the sign-in prompt. Verify with Show password that what is
   in the field matches the Parameter Store value exactly before clicking Connect.
   Never paste the value into chat, files, tickets, or logs; never record it here.
6. **After access is verified:** resume the publish run at its next step (Highrise
   sign-in first, then door revert, then the facade photo gate). Consider deleting
   the stale password parameter(s) once access is stable (operational
   recommendation in `PASSWORD_RECOVERY.md`, not an AWS doc step).
