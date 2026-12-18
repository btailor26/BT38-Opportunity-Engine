param([switch]$InstallSources)
$ErrorActionPreference = 'Stop'
$repo = 'https://github.com/btailor26/BT38-Opportunity-Engine.git'
$branch = 'test/integrated-live-20261218'
$root = Join-Path $env:LOCALAPPDATA 'BT38\OpportunityEngine'
function Invoke-Git {
  & git @args
  if ($LASTEXITCODE -ne 0) { throw "Git failed: $args" }
}
Write-Host 'BT38 local connector - preflight'
Get-CimInstance Win32_ComputerSystem | Select-Object Manufacturer,Model,@{n='RAM_GB';e={[math]::Round($_.TotalPhysicalMemory/1GB,1)}} | Format-List
Get-CimInstance Win32_VideoController | Select-Object Name,DriverVersion | Format-Table
Get-PSDrive -PSProvider FileSystem | Select-Object Name,@{n='Free_GB';e={[math]::Round($_.Free/1GB,1)}} | Format-Table
foreach ($cmd in @('git','python','node','npm','uv','ffmpeg','docker','ollama')) {
  $found = Get-Command $cmd -ErrorAction SilentlyContinue
  Write-Host "$cmd : $(if ($found) {'FOUND'} else {'MISSING'})"
}
if (-not $InstallSources) { Write-Host 'Preflight only. Run with -InstallSources to fetch pinned source repositories.'; return }
if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw 'Install Git for Windows first.' }
if (-not (Test-Path (Join-Path $root '.git'))) {
  if (Test-Path $root) { throw 'Destination exists but is not a Git checkout.' }
  New-Item -ItemType Directory -Force (Split-Path $root) | Out-Null
  Invoke-Git clone --branch $branch --single-branch $repo $root
}
Push-Location $root
try {
  if ((& git remote get-url origin) -ne $repo) { throw 'Unexpected repository origin.' }
  if ((& git branch --show-current) -ne $branch) { throw 'Unexpected branch.' }
  if (& git status --porcelain) { throw 'Local changes detected; refusing to overwrite.' }
  Invoke-Git pull --ff-only origin $branch
  $registry = Get-Content integrations/free-tools.json -Raw | ConvertFrom-Json
  $results = foreach ($tool in $registry.tools) {
    try {
      Invoke-Git submodule update --init --depth 1 -- $tool.path
      $actual = & git -C $tool.path rev-parse HEAD
      if ($LASTEXITCODE -ne 0 -or $actual -ne $tool.sha) { throw 'Pinned commit mismatch' }
      [pscustomobject]@{Tool=$tool.id;Source='PASS';Runtime='NOT TESTED';Error=''}
    } catch {
      [pscustomobject]@{Tool=$tool.id;Source='FAIL';Runtime='NOT TESTED';Error=$_.Exception.Message}
    }
  }
  $results | Format-Table -AutoSize
  $results | ConvertTo-Json | Set-Content (Join-Path $env:LOCALAPPDATA 'BT38\source-checks.json')
  Write-Host 'Source setup only. No services, model downloads, email or publishing activated.'
  if ($results.Source -contains 'FAIL') { throw 'One or more source checks failed.' }
} finally { Pop-Location }
