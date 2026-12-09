<#
.SYNOPSIS
    Step 15 TC-CD-04: Manual Rollback to a0f7b76b
.DESCRIPTION
    Complete rollback execution with baseline verification, deployment, and post-verification.
    Uses --cli-input-json file:// for reliable JSON passing.
.NOTES
    Run as: .\scripts\step15-rollback.ps1
    Requires: AWS CLI v2, profile hrm-demo-user, region ap-northeast-1
#>

param(
    [string]$Profile = "hrm-demo-user",
    [string]$Region = "ap-northeast-1",
    [string]$InstanceId = "i-00f6f2048fad68aa4",
    [string]$TargetSha = "a0f7b76bae414f80bf76439a319e12c7525db9f9",
    [string]$TargetShaShort = "a0f7b76b",
    [string]$DeploymentDir = "/opt/hrm",
    [string]$ComposeFile = "compose.demo.yml"
)

$AwsCli = "C:\Program Files\Amazon\AWSCLIV2\aws.exe"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$ErrorActionPreference = "Stop"

function Send-SSMCommand {
    param([string]$Command, [int]$Timeout = 60)
    $inputJson = @{
        InstanceIds = @($InstanceId)
        DocumentName = "AWS-RunShellScript"
        Parameters = @{ commands = @($Command) }
        TimeoutSeconds = $Timeout
    } | ConvertTo-Json -Depth 4 -Compress

    $tempFile = Join-Path $ScriptDir "ssm-temp-$([Guid]::NewGuid()).json"
    [System.IO.File]::WriteAllText($tempFile, $inputJson, [System.Text.Encoding]::UTF8)
    try {
        $cmdId = & $AwsCli ssm send-command `
            --cli-input-json file://$tempFile `
            --profile $Profile `
            --region $Region `
            --query 'Command.CommandId' --output text
        return $cmdId.Trim()
    }
    finally {
        if (Test-Path $tempFile) { Remove-Item -Force $tempFile -ErrorAction SilentlyContinue }
    }
}

function Wait-SSMCommand {
    param([string]$CommandId, [int]$MaxAttempts = 30, [int]$IntervalSec = 10)
    for ($i = 1; $i -le $MaxAttempts; $i++) {
        $result = & $AwsCli ssm get-command-invocation `
            --command-id $CommandId `
            --instance-id $InstanceId `
            --profile $Profile `
            --region $Region `
            --query '[Status, StandardOutputContent]' --output text 2>&1

        if ($result -like "Success*") {
            $output = $result -replace '^Success\s*', ''
            return @{ Status = "Success"; Output = $output.Trim() }
        }
        elseif ($result -like "Failed*" -or $result -like "TimedOut*" -or $result -like "Cancelled*") {
            $err = & $AwsCli ssm get-command-invocation `
                --command-id $CommandId `
                --instance-id $InstanceId `
                --profile $Profile `
                --region $Region `
                --query 'StandardErrorContent' --output text 2>&1
            throw "SSM Command $CommandId failed: $result`nError: $err"
        }
        Write-Host "  [$i/$MaxAttempts] Status: $result" -ForegroundColor Yellow
        Start-Sleep $IntervalSec
    }
    throw "SSM Command $CommandId timed out after $($MaxAttempts * $IntervalSec)s"
}

function Write-Phase {
    param([string]$Title)
    Write-Host "`n==========================================" -ForegroundColor Cyan
    Write-Host "  $Title" -ForegroundColor Cyan
    Write-Host "==========================================" -ForegroundColor Cyan
}

# ========================================================================
# PHASE 0: BASELINE VERIFICATION (Pre-Rollback)
# ========================================================================
Write-Phase "PHASE 0: BASELINE VERIFICATION"

$cmd = "cd $DeploymentDir && cat .deployed_sha 2>/dev/null || echo NOT_FOUND"
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Checking deployed SHA..."
$baseline = Wait-SSMCommand -CommandId $cmdId
$currentSha = $baseline.Output
Write-Host "Current deployed SHA: $currentSha" -ForegroundColor Green

$cmd = "cat $DeploymentDir/.env.runtime | grep IMAGE_TAG"
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Checking IMAGE_TAG in .env.runtime..."
$envCheck = Wait-SSMCommand -CommandId $cmdId
Write-Host "IMAGE_TAG: $($envCheck.Output)" -ForegroundColor Green

$cmd = "docker compose -f $DeploymentDir/$ComposeFile ps"
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Checking running containers..."
$containers = Wait-SSMCommand -CommandId $cmdId
Write-Host "Containers:`n$($containers.Output)" -ForegroundColor Green

$cmd = "curl -s http://127.0.0.1/api/health"
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Checking backend health..."
$beHealth = Wait-SSMCommand -CommandId $cmdId
Write-Host "Backend: $($beHealth.Output)" -ForegroundColor Green

$cmd = "curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1/"
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Checking frontend HTTP status..."
$feStatus = Wait-SSMCommand -CommandId $cmdId
Write-Host "Frontend HTTP: $($feStatus.Output)" -ForegroundColor Green

$cmd = "docker exec hrm-demo-db-1 psql -U hrm_demo -d hrm_demo -c \"SELECT count(*) FROM flyway_schema_history\""
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Checking DB baseline (Flyway history count)..."
$dbBaseline = Wait-SSMCommand -CommandId $cmdId
Write-Host "Flyway migrations: $($dbBaseline.Output)" -ForegroundColor Green

$cmd = "docker exec hrm-demo-db-1 psql -U hrm_demo -d hrm_demo -c \"SELECT count(*) FROM test_marker\""
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Checking test marker count (pre-rollback)..."
$markerPre = Wait-SSMCommand -CommandId $cmdId
Write-Host "Test marker count: $($markerPre.Output)" -ForegroundColor Green

# ========================================================================
# PHASE 1: ROLLBACK DEPLOYMENT
# ========================================================================
Write-Phase "PHASE 1: ROLLBACK DEPLOYMENT TO $TargetShaShort"

$cmd = "cd $DeploymentDir && sed -i 's/^IMAGE_TAG=.*/IMAGE_TAG=$TargetShaShort/' .env.runtime && grep IMAGE_TAG .env.runtime"
$cmdId = Send-SSMCommand -Command $cmd -Timeout 60
Write-Host "Updating IMAGE_TAG to $TargetShaShort..."
$tagUpdate = Wait-SSMCommand -CommandId $cmdId
Write-Host "Updated: $($tagUpdate.Output)" -ForegroundColor Green

$cmd = "cd $DeploymentDir && git fetch origin main && git reset --hard $TargetSha && ./deploy.sh"
$cmdId = Send-SSMCommand -Command $cmd -Timeout 300
Write-Host "Executing deployment (git fetch + reset + deploy.sh)..."
Write-Host "This may take 2-3 minutes..." -ForegroundColor Yellow
$deploy = Wait-SSMCommand -CommandId $cmdId -MaxAttempts 30 -IntervalSec 10
Write-Host "Deployment output:`n$($deploy.Output)" -ForegroundColor Green

# ========================================================================
# PHASE 2: POST-ROLLBACK VERIFICATION
# ========================================================================
Write-Phase "PHASE 2: POST-ROLLBACK VERIFICATION"

$cmd = "cat $DeploymentDir/.deployed_sha"
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Verifying deployment marker..."
$marker = Wait-SSMCommand -CommandId $cmdId
Write-Host ".deployed_sha: $($marker.Output)" -ForegroundColor Green
if ($marker.Output -notlike "*$TargetSha*") {
    throw "DEPLOYMENT MARKER MISMATCH: Expected $TargetSha, got $($marker.Output)"
}

$cmd = "cat $DeploymentDir/.env.runtime | grep IMAGE_TAG"
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Verifying IMAGE_TAG consistency..."
$tagVerify = Wait-SSMCommand -CommandId $cmdId
Write-Host "IMAGE_TAG: $($tagVerify.Output)" -ForegroundColor Green

$cmd = "docker compose -f $DeploymentDir/$ComposeFile ps"
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Verifying container images..."
$containersPost = Wait-SSMCommand -CommandId $cmdId
Write-Host "Containers:`n$($containersPost.Output)" -ForegroundColor Green

$cmd = "curl -s http://127.0.0.1/api/health"
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Verifying backend health..."
$beHealthPost = Wait-SSMCommand -CommandId $cmdId
Write-Host "Backend: $($beHealthPost.Output)" -ForegroundColor Green
if ($beHealthPost.Output -notlike '*UP*') { throw "BACKEND HEALTH CHECK FAILED" }

$cmd = "curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1/"
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Verifying frontend HTTP..."
$feStatusPost = Wait-SSMCommand -CommandId $cmdId
Write-Host "Frontend HTTP: $($feStatusPost.Output)" -ForegroundColor Green
if ($feStatusPost.Output -ne "200") { throw "FRONTEND HTTP CHECK FAILED: $($feStatusPost.Output)" }

$cmd = "docker exec hrm-demo-db-1 psql -U hrm_demo -d hrm_demo -c \"SELECT count(*) FROM flyway_schema_history\""
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Verifying DB persistence (Flyway history count)..."
$dbPost = Wait-SSMCommand -CommandId $cmdId
Write-Host "Flyway migrations: $($dbPost.Output)" -ForegroundColor Green

$cmd = "docker exec hrm-demo-db-1 psql -U hrm_demo -d hrm_demo -c \"SELECT count(*) FROM test_marker\""
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Verifying test marker count (post-rollback)..."
$markerPost = Wait-SSMCommand -CommandId $cmdId
Write-Host "Test marker count: $($markerPost.Output)" -ForegroundColor Green

# ========================================================================
# SUMMARY
# ========================================================================
Write-Phase "ROLLBACK SUMMARY (TC-CD-04)"

$dataPersisted = ($markerPre.Output -eq $markerPost.Output)

$results = @{
    "Pre-Rollback SHA" = $currentSha
    "Target SHA" = $TargetSha
    "Deployed SHA Marker" = $marker.Output
    "IMAGE_TAG" = $tagVerify.Output
    "Backend Health" = $beHealthPost.Output
    "Frontend HTTP" = $feStatusPost.Output
    "DB Flyway Count (pre)" = $dbBaseline.Output
    "DB Flyway Count (post)" = $dbPost.Output
    "Test Marker (pre)" = $markerPre.Output
    "Test Marker (post)" = $markerPost.Output
    "Data Persisted" = $dataPersisted
}

$results.GetEnumerator() | ForEach-Object {
    $color = "Yellow"
    if ($_.Value -eq $true -or $_.Value -like "*UP*" -or $_.Value -eq "200") { $color = "Green" }
    elseif ($_.Key -eq "Data Persisted" -and $_.Value -eq $false) { $color = "Red" }
    Write-Host "  $($_.Key): $($_.Value)" -ForegroundColor $color
}

if ($dataPersisted -and $beHealthPost.Output -like '*UP*' -and $feStatusPost.Output -eq "200") {
    Write-Host "`n✅ TC-CD-04 ROLLBACK: PASS" -ForegroundColor Green
    Write-Host "Ready for TC-CD-05 RESTORE APPROVAL" -ForegroundColor Cyan
}
else {
    Write-Host "`n❌ TC-CD-04 ROLLBACK: FAIL" -ForegroundColor Red
    exit 1
}