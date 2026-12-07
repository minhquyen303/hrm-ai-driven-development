$ErrorActionPreference = 'Stop'
$repository = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$envFile = Join-Path $repository '.env'
if (Test-Path -LiteralPath $envFile) {
    Write-Output '.env already exists; leaving it unchanged.'
    return
}
$bytes = New-Object byte[] 32
$rng = [Security.Cryptography.RandomNumberGenerator]::Create()
try { $rng.GetBytes($bytes) } finally { $rng.Dispose() }
$password = [Convert]::ToBase64String($bytes).TrimEnd('=').Replace('+', '-').Replace('/', '_')
$content = [IO.File]::ReadAllText((Join-Path $repository '.env.example'))
$content = $content.Replace('DB_PASSWORD=', 'DB_PASSWORD=' + $password)
[IO.File]::WriteAllText($envFile, $content, (New-Object Text.UTF8Encoding($false)))
Write-Output 'Created ignored .env with a generated local password; value not printed.'
