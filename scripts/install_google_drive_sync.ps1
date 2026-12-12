param(
    [Parameter(Mandatory = $true)]
    [string]$DriveRoot,
    [string]$StateDirectory = (Join-Path $env:LOCALAPPDATA 'Localeo/DocumentSyncDrive'),
    [ValidateRange(1, 1440)]
    [int]$IntervalMinutes = 10
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$taskName = 'Localeo-Documentation-Drive'
$description = 'Localeo - synchronisation documentaire vers 10_LOCALEO'
$identity = [Security.Principal.WindowsIdentity]::GetCurrent()
$repo = Split-Path -Parent $PSScriptRoot
$syncScript = Join-Path $PSScriptRoot 'sync_google_drive_docs.py'
$target = Get-Item -LiteralPath $DriveRoot
if (-not $target.PSIsContainer -or $target.Name -ne '10_LOCALEO') {
    throw 'Indiquer le dossier Google Drive 10_LOCALEO.'
}
$localState = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($StateDirectory)
$python = & py -3.14 -B -c 'import reportlab, sys; print(sys.executable)'
if ($LASTEXITCODE -ne 0 -or -not $python) {
    throw 'Python 3.14 avec ReportLab est requis pour les deux exports PDF.'
}
$python = $python.Trim()
$pythonw = Join-Path (Split-Path -Parent $python) 'pythonw.exe'
if (Test-Path -LiteralPath $pythonw -PathType Leaf) { $python = $pythonw }

$existing = Get-ScheduledTask -TaskPath '\' -TaskName $taskName -ErrorAction SilentlyContinue
if ($existing) {
    $account = $existing.Principal.UserId
    $ownerSid = if ($account -match '^S-\d-') { $account } else {
        [Security.Principal.NTAccount]::new($account).Translate([Security.Principal.SecurityIdentifier]).Value
    }
    if ($existing.Description -ne $description -or $ownerSid -ne $identity.User.Value) {
        throw "La tache $taskName existe deja et appartient a une autre configuration."
    }
}

$arguments = '-X utf8 -B "{0}" --drive-root "{1}" --state-dir "{2}" --apply' -f $syncScript, $target.FullName, $localState
$action = New-ScheduledTaskAction -Execute $python -Argument $arguments -WorkingDirectory $repo
$step = New-TimeSpan -Minutes $IntervalMinutes
$periodic = New-ScheduledTaskTrigger -Once -At (Get-Date).Add($step) -RepetitionInterval $step
$logon = New-ScheduledTaskTrigger -AtLogOn -User $identity.Name
$principal = New-ScheduledTaskPrincipal -UserId $identity.Name -LogonType Interactive -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -MultipleInstances IgnoreNew `
    -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 5)

Register-ScheduledTask -TaskPath '\' -TaskName $taskName -Description $description -Action $action `
    -Trigger @($periodic, $logon) -Principal $principal -Settings $settings -Force | Out-Null
Write-Output "$taskName installee pour $($identity.Name), toutes les $IntervalMinutes minutes, etat dans $localState."
