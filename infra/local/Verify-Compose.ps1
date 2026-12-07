# Run from any directory after Docker Desktop's Linux Engine is ready.
$ErrorActionPreference = 'Stop'
$repository = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$dockerCommand = Get-Command docker -ErrorAction SilentlyContinue
$docker = if ($dockerCommand) { $dockerCommand.Source } else { 'C:/Program Files/Docker/Docker/resources/bin/docker.exe' }
if (-not (Test-Path -LiteralPath $docker)) { throw 'Docker CLI is not installed.' }
function Invoke-Docker {
    & $docker @args
    if ($LASTEXITCODE -ne 0) { throw 'Docker verification command failed; see preceding diagnostics.' }
}
function Wait-Health([string]$url) {
    for ($attempt = 0; $attempt -lt 60; $attempt++) {
        try {
            $health = Invoke-RestMethod -Uri $url -TimeoutSec 5
            if ($health.status -eq 'UP') { return }
        } catch { }
        Start-Sleep -Seconds 2
    }
    throw 'Application did not become ready within the verification interval.'
}
function Get-DataMount([string]$containerId) {
    # Inspect only mounts; never print container environment/credentials.
    $mountJson = Invoke-Docker inspect --format '{{json .Mounts}}' $containerId
    $mounts = ($mountJson -join '') | ConvertFrom-Json
    $dataMount = @($mounts | Where-Object { $_.Destination -eq '/var/lib/postgresql/data' })
    if ($dataMount.Count -ne 1 -or $dataMount[0].Type -ne 'volume' -or $dataMount[0].Name -ne 'hrm-local_postgres_data') {
        throw 'PostgreSQL must mount the expected named volume at its data directory.'
    }
    return $dataMount[0].Name
}
Push-Location $repository
try {
    . (Join-Path $PSScriptRoot 'Load-LocalEnvironment.ps1')
    Invoke-Docker info --format '{{.ServerVersion}}'
    Invoke-Docker compose config --quiet
    Invoke-Docker compose up --build -d
    $healthUrl = 'http://127.0.0.1:' + $env:FRONTEND_PORT + '/api/health'
    Wait-Health $healthUrl
    Write-Output 'PASS: real frontend container proxies health to the backend.'
    $baseUrl = 'http://127.0.0.1:' + $env:FRONTEND_PORT
    try {
        Invoke-WebRequest -UseBasicParsing ($baseUrl + '/api/employees') -ErrorAction Stop | Out-Null
        throw 'Unexpected anonymous access outside GET health.'
    } catch {
        if (-not $_.Exception.Response -or [int]$_.Exception.Response.StatusCode -ne 403) { throw }
    }
    $tables = Invoke-Docker compose exec -T db psql -v ON_ERROR_STOP=1 -U $env:DB_USER -d $env:DB_NAME -tAc "SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' ORDER BY table_name;"
    if (($tables -join '').Trim() -ne 'flyway_schema_history') { throw 'Unexpected public tables.' }
    $before = Invoke-Docker compose exec -T db psql -v ON_ERROR_STOP=1 -U $env:DB_USER -d $env:DB_NAME -tAc "SELECT count(*) FROM flyway_schema_history WHERE version = '1' AND success;"
    if (($before -join '').Trim() -ne '1') { throw 'Expected one successful V1 migration.' }
    $historySql = "SELECT concat_ws('|', installed_rank, version, checksum, installed_on::text) FROM flyway_schema_history WHERE version = '1' AND success;"
    $historyBefore = ((Invoke-Docker compose exec -T db psql -v ON_ERROR_STOP=1 -U $env:DB_USER -d $env:DB_NAME -tAc $historySql) -join '').Trim()
    if ([string]::IsNullOrWhiteSpace($historyBefore)) { throw 'Missing migration signature before recreation.' }
    $containerBefore = ((Invoke-Docker compose ps -q db) -join '').Trim()
    $volumeBefore = Get-DataMount $containerBefore
    $createdBefore = ((Invoke-Docker volume inspect $volumeBefore --format '{{.CreatedAt}}') -join '').Trim()
    Invoke-Docker compose up -d --force-recreate db
    Invoke-Docker compose restart backend
    Wait-Health $healthUrl
    $containerAfter = ((Invoke-Docker compose ps -q db) -join '').Trim()
    if ($containerBefore -eq $containerAfter) { throw 'Database container was not recreated.' }
    $volumeAfter = Get-DataMount $containerAfter
    $createdAfter = ((Invoke-Docker volume inspect $volumeAfter --format '{{.CreatedAt}}') -join '').Trim()
    if ($volumeBefore -ne $volumeAfter -or $createdBefore -ne $createdAfter) { throw 'Named volume identity changed.' }
    $historyAfter = ((Invoke-Docker compose exec -T db psql -v ON_ERROR_STOP=1 -U $env:DB_USER -d $env:DB_NAME -tAc $historySql) -join '').Trim()
    $after = Invoke-Docker compose exec -T db psql -v ON_ERROR_STOP=1 -U $env:DB_USER -d $env:DB_NAME -tAc "SELECT count(*) FROM flyway_schema_history WHERE version = '1' AND success;"
    if (($after -join '').Trim() -ne '1' -or $historyBefore -ne $historyAfter) { throw 'Existing migration history was not preserved unchanged.' }
    Write-Output ('Volume: ' + $volumeAfter + '; created: ' + $createdAfter)
    Write-Output ('Database container before: ' + $containerBefore + '; after: ' + $containerAfter)
    Write-Output ('Preserved migration signature: ' + $historyAfter)
    Write-Output 'PASS: PostgreSQL/Flyway, no business tables, security and named-volume persistence.'
    Write-Output 'Containers remain running; database volume was not removed. Run frontend Playwright tests for browser verification.'
} finally {
    Pop-Location
}
