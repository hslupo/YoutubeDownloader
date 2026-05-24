$ErrorActionPreference = "Stop"

$projectRoot = Resolve-Path "$PSScriptRoot\.."
$publishExe = Join-Path $projectRoot "YoutubeDownloader\bin\Release\net10.0\win-x64\publish\YoutubeDownloader.exe"

if (-not (Test-Path $publishExe)) {
    throw "Publish output not found: $publishExe`nRun: dotnet publish .\\YoutubeDownloader\\YoutubeDownloader.csproj -c Release -r win-x64 --self-contained true"
}

$isccCommand = Get-Command ISCC -ErrorAction SilentlyContinue
$iscc = $isccCommand?.Source

if (-not $iscc) {
    $defaultIscc = "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe"
    if (Test-Path $defaultIscc) {
        $iscc = $defaultIscc
    }
}

if (-not $iscc) {
    $userIscc = "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe"
    if (Test-Path $userIscc) {
        $iscc = $userIscc
    }
}

if (-not $iscc) {
    throw "ISCC.exe not found. Install Inno Setup 6 or add ISCC to PATH."
}

$scriptFile = Join-Path $projectRoot "installer\YoutubeDownloader.win-x64.iss"

Write-Host "Using ISCC: $iscc"
Write-Host "Compiling:  $scriptFile"

& $iscc $scriptFile
if ($LASTEXITCODE -ne 0) {
    throw "ISCC failed with exit code $LASTEXITCODE"
}

$outputDir = Join-Path $projectRoot "artifacts\installer"
Get-ChildItem $outputDir | Select-Object Name, Length, LastWriteTime | Format-Table -AutoSize