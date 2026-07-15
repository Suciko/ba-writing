[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Target,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$RepositoryRoot = Split-Path -Parent $PSScriptRoot
$SourceSkills = Join-Path $RepositoryRoot '.claude\skills'
$TargetRoot = [System.IO.Path]::GetFullPath($Target)
$TargetSkills = Join-Path $TargetRoot '.claude\skills'
$SkillNames = @('ba-writing', 'ba-character-card-ingest', 'ba-official-blind-benchmark')

if ((Test-Path -LiteralPath $TargetSkills) -and -not $Force) {
    throw "Destination already exists: $TargetSkills. Re-run with -Force only after confirming replacement."
}

New-Item -ItemType Directory -Force -Path $TargetSkills | Out-Null
foreach ($SkillName in $SkillNames) {
    $Source = Join-Path $SourceSkills $SkillName
    if (-not (Test-Path -LiteralPath $Source)) {
        throw "Release package is missing Skill: $SkillName"
    }
    Copy-Item -LiteralPath $Source -Destination $TargetSkills -Recurse -Force
}

Write-Output "Installed public Skills to: $TargetSkills"
