# Dot-source before running Maven/Vite locally. Never print the values.
$repository = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$envFile = Join-Path $repository '.env'
if (-not (Test-Path -LiteralPath $envFile)) { throw 'Initialize .env first.' }
$allowed = @('DB_NAME', 'DB_USER', 'DB_PASSWORD', 'DB_HOST', 'DB_PORT', 'BACKEND_PORT', 'FRONTEND_PORT', 'API_PROXY_TARGET')
foreach ($line in [IO.File]::ReadAllLines($envFile)) {
    if ($line.Trim().StartsWith('#') -or [string]::IsNullOrWhiteSpace($line)) { continue }
    $pair = ($line -split '=', 2)
    if ($pair.Length -ne 2 -or $pair[0] -notin $allowed) { throw 'Unexpected entry in local .env.' }
    [Environment]::SetEnvironmentVariable($pair[0], $pair[1], 'Process')
}
if ([string]::IsNullOrWhiteSpace($env:DB_PASSWORD)) { throw 'Set a non-empty DB_PASSWORD in .env.' }
Write-Output 'Local environment loaded into this process; credentials not printed.'
