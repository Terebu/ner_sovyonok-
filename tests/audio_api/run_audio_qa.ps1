param([Parameter(Mandatory=$true)][string]$Python, [string]$OutputDirectory = (Join-Path $env:TEMP ('asnam-audio-' + [Guid]::NewGuid().ToString('N'))))
$ErrorActionPreference = 'Stop'
$runner = Join-Path $PSScriptRoot '../run_refactor.py'
& $Python -X utf8 $runner --case audio --output (Join-Path $OutputDirectory 'output')
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $Python -X utf8 $runner --case audio-state --output (Join-Path $OutputDirectory 'state')
exit $LASTEXITCODE
