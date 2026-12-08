param(
    [Parameter(Mandatory=$true)][string]$Python,
    [string]$OutputDirectory = (Join-Path $env:TEMP ('asnam-audio-qa-' + [Guid]::NewGuid().ToString('N')))
)
$ErrorActionPreference = 'Stop'
$taskMod = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
$taskGame = (Get-Item -LiteralPath $taskMod).Parent.Parent.FullName
$taskBase = (Get-Item -LiteralPath $taskGame).Parent.FullName
$taskEngine = Join-Path $taskBase 'lib/windows-x86_64/python.exe'
$taskBootstrap = Join-Path $taskBase 'Everlasting Summer.py'
if (-not (Test-Path -LiteralPath $Python -PathType Leaf)) { throw 'Supply the absolute path to Python with SoundCard/numpy installed.' }
& $Python -c 'import soundcard, numpy'
if ($LASTEXITCODE -ne 0) { throw 'Install requirements.txt in the selected Python environment.' }
if (Test-Path -LiteralPath $OutputDirectory) { throw 'OutputDirectory must be new, to prevent stale results.' }
New-Item -ItemType Directory -Path $OutputDirectory | Out-Null

function Invoke-AsnamAudioCase([string]$Source, [string]$TemporaryName, [string]$Mode, [string]$Folder, [string]$Report) {
    $target = Join-Path $taskMod ('tests/' + $TemporaryName + '.rpy')
    $compiled = $target + 'c'
    if ((Test-Path -LiteralPath $target) -or (Test-Path -LiteralPath $compiled)) { throw "Reserved test file already exists: $target" }
    $resultDir = Join-Path $OutputDirectory $Folder
    New-Item -ItemType Directory -Path $resultDir | Out-Null
    $recorder = $null
    $names = @('NS_LAUNCH_SMOKE','NS_AUDIO_API_QA','NS_AUDIO_MISC_QA','RENPY_PERFORMANCE_TEST')
    $before = @{}
    foreach ($name in $names) { $before[$name] = [Environment]::GetEnvironmentVariable($name,'Process') }
    $installed = $false
    try {
        Copy-Item -LiteralPath (Join-Path $PSScriptRoot $Source) -Destination $target
        $installed = $true
        if ($Mode -eq 'NS_AUDIO_API_QA') {
            $recordScript = Join-Path $PSScriptRoot 'loopback.py'
            $recorder = Start-Process -FilePath $Python -ArgumentList @('-X','utf8',('"'+$recordScript+'"'),('"'+$resultDir+'"')) -WindowStyle Hidden -PassThru -RedirectStandardOutput (Join-Path $resultDir 'recorder.log') -RedirectStandardError (Join-Path $resultDir 'recorder.err')
            $deadline = [DateTime]::UtcNow.AddSeconds(20)
            while (-not (Test-Path -LiteralPath (Join-Path $resultDir 'recorder_ready'))) {
                if ($recorder.HasExited -or [DateTime]::UtcNow -gt $deadline) { throw 'WASAPI recorder failed to initialize; inspect recorder.err.' }
                Start-Sleep -Milliseconds 100
            }
        }
        $env:NS_LAUNCH_SMOKE = $resultDir
        $env:NS_AUDIO_API_QA = $null
        $env:NS_AUDIO_MISC_QA = $null
        [Environment]::SetEnvironmentVariable($Mode,'1','Process')
        $env:RENPY_PERFORMANCE_TEST = '0'
        Push-Location -LiteralPath $taskBase
        try {
            & $taskEngine $taskBootstrap '.' *> (Join-Path $resultDir 'engine.log')
            if ($LASTEXITCODE -ne 0) { throw "Ren'Py failed; inspect $resultDir" }
        } finally { Pop-Location }
        $reportPath = Join-Path $resultDir $Report
        if (-not (Test-Path -LiteralPath $reportPath)) { throw "Missing report: $reportPath" }
        $result = Get-Content -LiteralPath $reportPath -Raw | ConvertFrom-Json
        if ($result.ok -ne $true) { throw "QA reported a failure: $reportPath" }
    } finally {
        if ($recorder) {
            Set-Content -LiteralPath (Join-Path $resultDir 'recorder_stop') -Value '1'
            if (-not $recorder.WaitForExit(5000)) { Stop-Process -Id $recorder.Id }
        }
        if ($installed) {
            foreach ($file in @($target,$compiled)) {
                if (Test-Path -LiteralPath $file) { Remove-Item -LiteralPath $file }
            }
        }
        foreach ($name in $names) { [Environment]::SetEnvironmentVariable($name,$before[$name],'Process') }
    }
}

Invoke-AsnamAudioCase 'audio_api_qa.rpy.source' 'ns_audio_api_qa_temp' 'NS_AUDIO_API_QA' 'audio' 'architecture_audio_result.json'
Invoke-AsnamAudioCase 'audio_api_regression.rpy.source' 'ns_audio_misc_qa_temp' 'NS_AUDIO_MISC_QA' 'routes' 'audio_api_regression.json'
Write-Output "Reports: $OutputDirectory"
