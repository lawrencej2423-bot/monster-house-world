# PASSWORD_RECOVERY.md — Regaining Windows Administrator Access Without the Original .pem

**Situation this is written for:** EC2 instance **i-05a00e41468f1f56b** ("Monster House Studio",
Windows Server 2022, us-east-2, public IPv4 3.20.221.183, **no Elastic IP**). The original key
pair's private key file (`monster-house-studio.pem`) is lost/unavailable, so the EC2 console's
"Get Windows password" cannot decrypt anything. The instance **is SSM-managed**: the SSM agent
is online under instance role **MonsterHouseSSMRole** (AmazonSSMManagedInstanceCore) and
**Run Command works**. That fact is what makes Route A possible and best.

**Key fact that shapes everything below** [verified-from-docs]: an EC2 instance's key pair is
fixed at launch and cannot be changed on the instance itself. Every documented "lost key pair"
recovery either (a) bypasses the key pair entirely (Route A), or (b) produces a **replacement
instance** launched with a new key pair (Routes B and C). There is no documented way to attach a
new key pair to the existing instance in place.

Marking: **[V]** = verified from current AWS documentation (links at the end). **[U]** =
uncertain / version-dependent / not stated in the docs.

---

## ROUTE A — PRIMARY: EC2Rescue `ResetAccess` via Run Command (online, no key pair involved)

Run the AWS-managed Run Command document **`AWSSupport-RunEC2RescueForWindowsTool`** with
`Command=ResetAccess` directly against the running instance. EC2Rescue resets the **built-in
local Administrator** password to a random value on the live OS and stores it, encrypted, in
SSM Parameter Store. No stop, no reboot, no helper instance, no AMI, no key pair. [V]

### What it does, precisely [V]
- Downloads and verifies EC2Rescue for Windows Server on the instance, imports its PowerShell
  module, and runs the `ResetAccess` action.
- The local Administrator password of **the current instance** is reset to a randomly generated
  password.
- The password is stored as a SecureString in Parameter Store at
  **`/EC2Rescue/Password/<INSTANCE_ID>`**, encrypted with the default KMS key
  (**alias/aws/ssm**) unless you pass your own KMS key ID in `Parameters`.
- The command output provides a link to the parameter in Parameter Store.
- It does **not** create a new user, does **not** touch the key pair, and per the docs the
  procedure targets an **online instance** — no stop/start or reboot is part of it.

### Prerequisite (the one gap on this instance) [V]
- The instance's IAM role must have a policy granting permission to **write the encrypted
  password to Parameter Store** (`ssm:PutParameter` on the `/EC2Rescue/Password/...` parameter,
  plus KMS encrypt permissions if a custom key is used). **AmazonSSMManagedInstanceCore alone
  is not stated to include this** — the doc provides a ready-made policy (one variant for the
  default KMS key, one for a custom key). Copy the policy **verbatim** from the doc page rather
  than retyping it: the doc's body text names the parameter `/EC2Rescue/Password/<INSTANCE_ID>`
  (singular "Password") while its policy example's resource ARN uses `EC2Rescue/Passwords`
  (plural) — copy exactly, don't "fix" it from memory. [V for the requirement; U on which
  spelling the live policy example uses — resolve by copying from the page]
- Attach the policy to **MonsterHouseSSMRole**, then **wait a few minutes** before running the
  reset (doc's explicit instruction). [V]

### Steps
1. **[V]** IAM console → role **MonsterHouseSSMRole** → add the doc's ResetAccess policy
   (default-KMS variant) as an inline policy. Wait a few minutes.
2. **[V]** Systems Manager console → **Run Command** → **Run a command** → select document
   **`AWSSupport-RunEC2RescueForWindowsTool`**. (Console click-path is the standard Run Command
   flow; the document name and parameters below are the documented part. [U] on exact clicks)
3. **[V]** Set parameters: **Command = `ResetAccess`**; **Parameters = leave empty** (uses the
   default KMS key alias/aws/ssm). Only set Parameters to a KMS key ID if you deliberately want
   your own key.
4. **[V]** Target instance **i-05a00e41468f1f56b** manually → **Run**.
5. **[V]** Wait for the command to reach Success. The output links to Parameter Store.
   Equivalent documented CLI form:
   `aws ssm send-command --instance-ids "i-05a00e41468f1f56b" --document-name "AWSSupport-RunEC2RescueForWindowsTool" --parameters "Command=ResetAccess"`
6. **[V]** Systems Manager → **Parameter Store** → **`/EC2Rescue/Password/i-05a00e41468f1f56b`**
   → **Show value** → the Administrator password is displayed **in plaintext** (see handling
   notes below). Use it to sign in as **Administrator** via Fleet Manager Remote Desktop / RDP
   to 3.20.221.183 (the IP does **not** change on this route).

### Why this is primary for this instance
- SSM access already exists and works — this route uses exactly that channel.
- Zero disruption: instance keeps running, public IP 3.20.221.183 unchanged, all staged files
  and installs untouched, nothing to relaunch or re-stage.
- Fastest documented path from "SSM works" to "valid Administrator credentials in hand."
- The lost .pem becomes irrelevant for regaining access. (The instance's key pair record stays
  as-is; "Get Windows password" remains unusable, but it is no longer needed.)

---

## ROUTE B — AWSSupport-ResetAccess Automation runbook (offline, AMI-based)

The Systems Manager Automation runbook **`AWSSupport-ResetAccess`** automates an offline rescue.
Be precise about what it does for Windows — it is widely misunderstood:

### What it actually does on Windows [V]
- Deploys a temporary VPC via an **EC2Rescue CloudFormation stack**, launches a temporary
  **SSM-enabled helper instance** in the same AZ.
- **Stops your original instance** and creates a backup. Detaches the original root volume and
  attaches it to the helper.
- Runs EC2Rescue on the helper against the offline volume: EC2Rescue **re-enables password
  generation for the built-in local Administrator** by using EC2Config or EC2Launch on the
  attached root volume. It does **not** reset the password to a known value and does **not**
  create any new Windows user.
- Reattaches the root volume, creates a **password-enabled AMI**, restarts the original
  instance, terminates the helper/VPC/stack.
- On restart, the original instance generates a new Administrator password — decryptable from
  the EC2 console **only with the key pair currently assigned to the instance, i.e. the lost
  one**. So for a *lost password* (key in hand) the runbook alone fixes it; for a *lost key
  pair* (our case) the actual deliverable is the **password-enabled AMI**: you **launch a new
  instance from that AMI and select a key pair you own** at launch, then use Get Windows
  password with the new .pem. [V]
- **No new key pair is created by the runbook for Windows**, and nothing is written to
  Parameter Store for Windows. (The Parameter Store key write — `/ec2rl/openssh/<instance
  ID>/key` — is the **Linux** behavior only.) [V]
- **"EC2Rescue" is not a Windows user.** In current docs the name refers to the tool, the
  CloudFormation stack, the helper instance, and the AMIs. No current AWS doc for any of these
  routes describes creating a local "EC2Rescue" account; all describe the built-in
  Administrator only. [V — by the docs' explicit wording]
- The **target instance does not need to be SSM-managed** for this route (the helper is the
  SSM-enabled one; the target is worked on offline, stopped). [V]
- Side effects: instance is **stopped** during the run (explicit doc warning); data on instance
  store volumes is lost (this instance has none — EBS root only); **public IP changes if no
  Elastic IP is associated — true here, 3.20.221.183 would be lost**; the two AMIs **remain in
  the account** after everything else is auto-deleted: backup AMI named
  `AWSSupport-EC2Rescue:<InstanceID>` and `AWSSupport-EC2Rescue: Password-enabled AMI from
  <Instance ID>`. [V]

### Prerequisites / permissions [V]
- Caller (or the AutomationAssumeRole) needs the **AmazonSSMAutomationRole** managed policy
  **plus** the doc's custom "IAM Policy for AWSSupport-ResetAccess" (EC2Rescue permissions
  across IAM/EC2/CloudFormation/SSM). The caller identity also needs at least
  `ssm:StartAutomationExecution`, `ssm:GetAutomationExecution`, and `ssm:GetParameter` to run
  it and read the output.
- **HelperInstanceProfileName**: if you supply an existing instance profile, its role must
  trust `ec2.amazonaws.com` and have **AmazonSSMManagedInstanceCore**. If left empty, the
  automation creates the helper role/profile for you, which needs extra IAM-create permissions
  the standard policy doesn't grant. (MonsterHouseSSMRole's profile could serve as the helper
  profile. [U] — inference from the stated requirement, not a doc statement about this role)
- **SubnetId**: optional; default `CreateNewVPC` builds a temporary VPC — your account must
  have VPC quota headroom (default limit 5 VPCs/Region) or the automation fails without
  changing the instance. Alternatively pass an existing subnet in the same AZ (us-east-2c).
- Parameters: `InstanceId` (required), `SubnetId` (default CreateNewVPC),
  `EC2RescueInstanceType`, `HelperInstanceProfileName`, `AutomationAssumeRole` (optional).
  [U] Default helper size differs between doc versions: the SSM User Guide console procedure
  says default **t3.medium**; the runbook reference lists valid values t2.small | t2.medium |
  t2.large with default **t2.small**. Check the live runbook version in the console.

### Steps
1. **[V]** (If not running as an admin identity) Create the automation role: attach
   **AmazonSSMAutomationRole** + the doc's custom policy; note its ARN.
2. **[V]** EC2 console → **Key pairs** → **Create key pair** (e.g. name it clearly as the new
   studio key) → **download the .pem — this is the only copy; store it safely** (see handling).
3. **[V]** Systems Manager console → **Automation** → **Execute automation** → **Owned by
   Amazon** → **AWSSupport-ResetAccess** → Next → **Simple execution** → Document version =
   highest default.
4. **[V]** Input parameters: **InstanceId** = `i-05a00e41468f1f56b`; **SubnetId** = leave
   default (CreateNewVPC) or an existing us-east-2c subnet; **EC2RescueInstanceType** = default;
   **HelperInstanceProfileName** = existing profile or empty (see permissions above);
   **AutomationAssumeRole** = the role from step 1 (or empty to run as your own identity).
   → **Execute**.
5. **[V]** Monitor the execution's **Steps** tab to completion; then **Descriptions → View
   output** and note the **password-enabled AMI ID** (output
   `getWindowsPasswordEnabledAmi.ImageId`) and backup AMI ID.
6. **[V]** EC2 console → **AMIs** → select the password-enabled AMI → **Launch instance from
   AMI** → match the original's instance type (m7i-flex.large), VPC, subnet, security group
   (launch-wizard-2), and IAM role (MonsterHouseSSMRole) → for **Key pair**, select the **new
   key pair from step 2** → Launch.
7. **[V]** On the new instance: EC2 console → select it → **Connect → RDP client → Get
   password** → upload the **new .pem** → **Decrypt password** → Administrator password shown
   **in plaintext** (see handling). Sign in via RDP/Fleet Manager to the new instance's
   **current** public DNS/IP.
8. **[V]** After verifying the new instance (all staged content rides along in the AMI),
   terminate the original instance. Keep or deregister the two rescue AMIs deliberately —
   they persist and incur snapshot storage until removed.

---

## ROUTE C — Manual fallback: new key pair + EC2Launch v2 offline volume edit

The fully manual version of the same idea, per the EC2 User Guide's "Reset Windows admin
password for EC2 instance using EC2Launch v2" (Windows Server 2022 AMIs use the **EC2Launch
v2** agent; the guide directs all AMIs that include EC2Launch v2 to this procedure). [V]

### Steps
1. **[V] Verify EC2Launch v2 is running** (before touching anything): EC2 console → instance
   → **Actions → Monitor and troubleshoot → Get system log** → look for an entry like
   `Launch: EC2Launch v2 service v2.0.124`. (On this instance it can equally be checked over
   the working SSM channel. [U] — SSM check is our adaptation, not the doc's)
2. **[V] Create the new key pair**: EC2 console → **Key pairs** → **Create key pair** →
   download and safeguard the .pem. (Only if you want to reuse the *same name* as the lost
   pair must you first delete the existing key pair.)
3. **[V] Replace the instance** (required because the key is lost — the doc embeds this inside
   its Step 2): note the original's instance type, VPC, subnet, security group, IAM role →
   select instance → **Actions → Image and templates → Create image** → wait for the AMI to be
   **available** → **Launch instance from AMI** with the same settings and the **new key pair**
   → transfer the Elastic IP (none here) and any extra EBS volumes → terminate the original.
   From here, "original instance" means the replacement.
4. **[V] Stop and detach**: **Instance state → Stop instance** → wait for **Stopped** →
   **Storage** tab: note the **Root device name** and the root volume's ID → **Volumes** →
   select it → **Actions → Detach Volume** → wait for **available**.
5. **[V] Temporary instance**: launch a Windows instance in the **same AZ** from an AMI of a
   **different Windows version** than the original (mandatory, to avoid disk signature
   collisions — e.g. a Server 2019 base AMI against our 2022 volume), with its own key pair →
   **Volumes** → select the detached root volume → **Actions → Attach Volume** → temporary
   instance, device **`xvdf`**.
6. **[V] Delete the .run-once file**: RDP into the temporary instance → **Disk Management** →
   bring the attached disk **online** → delete
   **`D:\ProgramData\Amazon\EC2Launch\state\.run-once`** (drive letter may vary). Deleting it
   makes EC2Launch v2 re-run **all** tasks with frequency `once` on next boot — which includes
   **setting the administrator password**. ⚠️ Any other run-once scripts will also re-run.
   [V]
7. **[V] Reattach and start**: detach the volume from the temporary instance → **Attach
   Volume** to the original instance with device **`/dev/sda1`** → wait for `in-use` →
   **Instance state → Start instance**.
8. **[V] Get the password**: EC2 console → instance → **Connect → RDP client → Get password**
   → upload the **new .pem** → **Decrypt password** → password displayed **in plaintext**.
   Connect using the instance's **current public DNS** — stop/start gives it a **new public
   IP** (no EIP here). Terminate the temporary instance when done.

### EC2Launch (v1) variant — only if an AMI has no v2 agent [V]
Same stop/detach/attach-to-temp flow, but on the temporary instance you run the **EC2Rescue
GUI**: download/extract EC2Rescue → **Offline instance** → select the **xvdf** disk →
**Diagnose and Rescue** → check **Reset Administrator Password** → **Rescue** → detach,
reattach as `/dev/sda1`, start, Get Windows password with the new key pair.
Note on the older technique the task asked about: editing EC2Launch's settings/agent config
and re-arming the **InitializeInstance** scheduled task is the legacy v1-era method seen in
older posts; it is **not** the procedure in the current AWS docs — the current documented v1
procedure is the EC2Rescue GUI flow above. [U — legacy method not covered by current docs]

---

## ⚠️ Plaintext exposure points — handle carefully

- **Route A:** Parameter Store **Show value** displays the Administrator password **in
  plaintext** in the console, and anyone with `ssm:GetParameter` + `kms:Decrypt` on
  alias/aws/ssm can read it afterward. Copy it **only** into the RDP/Fleet Manager sign-in
  prompt. Never paste it into chat, files, tickets, or logs. After access is regained,
  consider deleting the `/EC2Rescue/Password/i-05a00e41468f1f56b` parameter (operational
  recommendation, not an AWS doc step).
- **Routes B & C:** the EC2 console **Get Windows password → Decrypt password** dialog shows
  the Administrator password **in plaintext** on screen. Same rule: straight into the sign-in
  prompt, nowhere else.
- **Routes B & C:** the **new .pem downloads exactly once** at key-pair creation. If it is
  lost, the whole problem repeats. Store it in a durable, access-controlled location
  immediately; never paste its contents into chat or commit it to any repo (this project's
  standing rule: no secrets in the GitHub repo).

## Sources (AWS documentation)
- Reset passwords and SSH keys on EC2 instances (AWSSupport-ResetAccess) — Systems Manager User Guide:
  https://docs.aws.amazon.com/systems-manager/latest/userguide/automation-ec2reset.html
- AWSSupport-ResetAccess runbook reference (parameters/outputs):
  https://docs.amazonaws.cn/en_us/systems-manager-automation-runbooks/latest/userguide/automation-awssupport-resetaccess.html
- Troubleshoot impaired Windows instance with EC2Rescue and Systems Manager (AWSSupport-RunEC2RescueForWindowsTool, ResetAccess → Parameter Store):
  https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2rw-ssm.html
- Reset the Windows administrator password for an Amazon EC2 Windows instance (method index):
  https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ResettingAdminPassword.html
- …using EC2Launch v2 (.run-once procedure):
  https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ResettingAdminPassword_EC2Launchv2.html
- …using EC2Launch (EC2Rescue GUI offline procedure):
  https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ResettingAdminPassword_EC2Launch.html
- Replace a lost key pair for an EC2 Windows instance — AWS re:Post Knowledge Center:
  https://repost.aws/knowledge-center/ec2-windows-replace-lost-key-pair
