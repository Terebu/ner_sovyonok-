$ErrorActionPreference = 'Stop'
foreach ($showcaseStep in @('prepare.py', 'audit.py', 'capture.py', 'render.py', 'verify.py')) {
    & python (Join-Path -Path $PSScriptRoot -ChildPath $showcaseStep)
    if ($LASTEXITCODE -ne 0) { throw "Showcase step failed: $showcaseStep" }
}
