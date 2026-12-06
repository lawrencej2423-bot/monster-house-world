# ============================================================================
# stage_project.ps1 -- Monster House Highrise world: on-box project staging
#
# Run this ON the Windows EC2 finisher box (Monster House Studio), in an
# elevated PowerShell, AFTER:
#   1. Python 3 is installed and on PATH (`python --version` works), and
#   2. the repo zip from GitHub (lawrencej2423-bot/monster-house-world,
#      branch main) has been downloaded and extracted so the repo root is:
#          C:\MonsterHouse\repo\monster-house-world-main
#
# What it does -- exactly mirrors .github/workflows/finisher.yml Step 1
# (with --interior-wins, per the games-inside-the-house integration) and
# Step 5 (assemble the project staging folder):
#   1. Runs 12-finisher\convert_placements.py against the repo root with
#      --interior-wins, writing staging\Placements.lua.
#   2. Assembles staging\project\ with:
#          Assets\Scripts\  builder, card-game, party-game, interior and
#                           atmosphere Lua + the generated Placements.lua
#          Assets\UI\       party-game UXML files
#          Manifests\       the five source JSON manifests
#   3. Prints a verification listing (every staged file + counts).
#
# Output lands next to the repo:
#   C:\MonsterHouse\repo\monster-house-world-main\staging\Placements.lua
#   C:\MonsterHouse\repo\monster-house-world-main\staging\project\...
#
# Expected result (verified locally 2026-11-22 against the same repo):
#   converter: 203 placements total (interior 79, layout 47, facade 77),
#              Placements.lua ~76,818 bytes
#   staged:    18 .lua in Assets\Scripts, 3 .uxml in Assets\UI,
#              5 .json in Manifests  (26 files total)
#
# This script does NOT open Unity / Studio Hub and does NOT upload
# anything. Staging is the last fully-automated step; the interactive
# Studio session (project creation, owner Highrise sign-in, Play,
# Upload) happens after this, per 12-finisher\FINISHER_RUNBOOK.md.
# ============================================================================

$ErrorActionPreference = "Stop"

$Repo = "C:\MonsterHouse\repo\monster-house-world-main"

if (-not (Test-Path $Repo)) {
    throw "Repo root not found: $Repo -- extract the repo zip there first (see header)."
}
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    throw "python not found on PATH -- install Python 3 first (see header)."
}

Set-Location $Repo

# ---------------------------------------------------------------------------
# Pre-flight: every source the staging step copies must exist.
# (All of these were verified present in the repo on 2026-11-22.)
# ---------------------------------------------------------------------------
$required = @(
    "12-finisher\convert_placements.py",
    "05-builder\builder.lua",
    "01-layout\layout_manifest.json",
    "02-house-facade\facade_manifest.json",
    "10-interior\interior_manifest.json",
    "11-atmosphere\atmosphere_manifest.json",
    "06-assets\assets_manifest.json"
)
$missing = @()
foreach ($rel in $required) {
    if (-not (Test-Path (Join-Path $Repo $rel))) { $missing += $rel }
}
foreach ($glob in @("03-scripts-card-games\*.lua", "10-interior\*.lua", "11-atmosphere\*.lua")) {
    if (-not (Get-ChildItem (Join-Path $Repo $glob) -ErrorAction SilentlyContinue)) {
        $missing += $glob
    }
}
if (-not (Get-ChildItem (Join-Path $Repo "04-scripts-party-games") -Recurse -Filter *.lua)) {
    $missing += "04-scripts-party-games\**\*.lua"
}
if (-not (Get-ChildItem (Join-Path $Repo "04-scripts-party-games") -Recurse -Filter *.uxml)) {
    $missing += "04-scripts-party-games\**\*.uxml"
}
if ($missing.Count -gt 0) {
    throw "Missing staging sources:`n  $($missing -join "`n  ")"
}
Write-Host "Pre-flight OK: all staging sources present."

# ---------------------------------------------------------------------------
# Step 1 -- manifests -> Placements.lua (finisher Step 1, --interior-wins)
# ---------------------------------------------------------------------------
New-Item -ItemType Directory -Force "staging" | Out-Null
python "12-finisher\convert_placements.py" . --interior-wins -o "staging\Placements.lua"
if ($LASTEXITCODE -ne 0) { throw "Placement conversion failed (exit $LASTEXITCODE)" }
$placements = Get-Item "staging\Placements.lua"
Write-Host "Placements.lua generated: $($placements.Length) bytes (expect ~76818)"

# ---------------------------------------------------------------------------
# Step 5 -- assemble the project staging folder (finisher Step 5, verbatim)
# ---------------------------------------------------------------------------
$stage = "staging\project"
New-Item -ItemType Directory -Force "$stage\Assets\Scripts" | Out-Null
New-Item -ItemType Directory -Force "$stage\Assets\UI" | Out-Null
New-Item -ItemType Directory -Force "$stage\Manifests" | Out-Null

# World scripts (builder + stations + interior + atmosphere)
Copy-Item "05-builder\builder.lua" "$stage\Assets\Scripts\"
Copy-Item "03-scripts-card-games\*.lua" "$stage\Assets\Scripts\"
Get-ChildItem "04-scripts-party-games" -Recurse -Filter *.lua | Copy-Item -Destination "$stage\Assets\Scripts\"
Get-ChildItem "04-scripts-party-games" -Recurse -Filter *.uxml | Copy-Item -Destination "$stage\Assets\UI\"
Copy-Item "10-interior\*.lua" "$stage\Assets\Scripts\"
Copy-Item "11-atmosphere\*.lua" "$stage\Assets\Scripts\"

# The generated Placements module (from Step 1 above)
Copy-Item "staging\Placements.lua" "$stage\Assets\Scripts\Placements.lua"

# Manifests ride along for reference / re-conversion
Copy-Item "01-layout\layout_manifest.json" "$stage\Manifests\"
Copy-Item "02-house-facade\facade_manifest.json" "$stage\Manifests\"
Copy-Item "10-interior\interior_manifest.json" "$stage\Manifests\"
Copy-Item "11-atmosphere\atmosphere_manifest.json" "$stage\Manifests\"
Copy-Item "06-assets\assets_manifest.json" "$stage\Manifests\"

# ---------------------------------------------------------------------------
# Verification listing
# ---------------------------------------------------------------------------
Write-Host ""
Write-Host "=== Staged project: $((Resolve-Path $stage).Path) ==="
Get-ChildItem $stage -Recurse -File | Sort-Object FullName | ForEach-Object {
    "{0,8}  {1}" -f $_.Length, $_.FullName.Substring((Resolve-Path $stage).Path.Length + 1)
}
$luaCount   = (Get-ChildItem "$stage\Assets\Scripts" -Filter *.lua).Count
$uxmlCount  = (Get-ChildItem "$stage\Assets\UI" -Filter *.uxml).Count
$jsonCount  = (Get-ChildItem "$stage\Manifests" -Filter *.json).Count
Write-Host ""
Write-Host "Counts: Scripts .lua = $luaCount (expect 18), UI .uxml = $uxmlCount (expect 3), Manifests .json = $jsonCount (expect 5)"
if ($luaCount -ne 18 -or $uxmlCount -ne 3 -or $jsonCount -ne 5) {
    Write-Warning "Counts differ from the locally verified expectation -- check the listing above before opening Studio."
} else {
    Write-Host "STAGING OK -- matches the locally verified counts."
}
