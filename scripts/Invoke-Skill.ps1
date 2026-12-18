<#
.SYNOPSIS
PowerShell runner for standalone skill repository res-deliberate-practice-30day-curriculum.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/res-deliberate-practice-30day-curriculum'
)

$ErrorActionPreference = 'Stop'
$SkillId = '461'
$SkillSlug = 'res-deliberate-practice-30day-curriculum'
$RepoUrl = 'https://github.com/vbc-official/res-deliberate-practice-30day-curriculum.git'

$RequiredInputs = @(
    @{ Field = 'Target Skill'; Detail = 'Specific skill and real-world performance standard (e.g., SQL query optimization, technical writing, Python testing).' },
    @{ Field = 'Current Baseline'; Detail = 'Honest assessment of current proficiency and known weak spots.' },
    @{ Field = 'Daily Time Budget'; Detail = 'Available focused minutes per day (e.g., 45-90 minutes) and days per week.' },
    @{ Field = 'Feedback Mechanisms'; Detail = 'Available tools for verification (automated tests, rubrics, peers, recordings, benchmarks).' }
)
$Checklist = @(
    'Sub-skill decomposition map with bottleneck priorities.',
    'Day-by-day 30-day schedule calibrated to the stated time budget.',
    'Objective feedback rubric and error-tracking template.',
    'Day-7, 14, 21 checkpoints and Day-30 capstone evaluation spec.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Designing 30-Day Deliberate Practice Curricula for Rapid Skill Acquisition'
            Category = 'Research, Learning & Critical Thinking'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
