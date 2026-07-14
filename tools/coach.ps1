<#
.SYNOPSIS
    Open a coaching session scoped to a single student.

.DESCRIPTION
    Launches Claude Code with its working directory set to one student's folder.
    That working directory is what does the scoping: Claude inherits the coaching
    product's context from the repo-root CLAUDE.md (it still knows what this
    product is), but the student folder is its world, and the scope-guard hook
    hard-blocks any reach into another student's folder.

.EXAMPLE
    .\tools\coach.ps1 M000001
#>
param(
    [Parameter(Mandatory = $true, HelpMessage = "Student ID, e.g. M000001")]
    [ValidatePattern('^[A-Z]\d{6}$')]
    [string]$StudentId
)

$ErrorActionPreference = 'Stop'

$repo = Split-Path $PSScriptRoot -Parent
$dir = Join-Path $repo "students\$StudentId"

if (-not (Test-Path $dir)) {
    throw "No folder for student $StudentId. Create one with: python tools/new-student.py <last-initial>"
}

Write-Host "Scoped session: student $StudentId" -ForegroundColor Cyan
Write-Host "Other students' folders are blocked for this session." -ForegroundColor DarkGray
Write-Host ""

Set-Location $dir
claude
