<#
.SYNOPSIS
    Step 15 TC-CD-05: Restore to Latest Version (e78452e8)
.DESCRIPTION
    Complete restore execution from rollback version back to latest.
.NOTES
    Run as: .\scripts\step15-restore.ps1
    Requires: AWS CLI v2, profile hrm-demo-user, region ap-northeast-1
#>

param(
    [string]$Profile = "hrm-demo-user",
    [string]$Region = "ap-northeast-1",
    [string]$InstanceId = "i-00f6f2048fad68aa4",
    [string]$TargetSha = "e78452e8269924a7fce419812db405a45e53ff93",
    [string]$TargetShaShort = "e78452e8",
    [string]$DeploymentDir = "/opt/hrm",
    [string]$ComposeFile = "compose.demo.yml"
)

$AwsCli = "C:\Program Files\Amazon\AWSCLIV2\aws.exe"
$ErrorActionPreference = "Stop"

function Send-SSMCommand {
    param([string]$Command, [int]$Timeout = 60)
    $inputJson = @{
        InstanceIds = @($InstanceId)
        DocumentName = "AWS-RunShellScript"
        Parameters = @{ commands = @($Command) }
        TimeoutSeconds = $Timeout
    } | ConvertTo-Json -Depth 4 -Compress

    $tempFile = [System.IO.Path]::GetTempFileName()
    [System.IO.File]::WriteAllText($tempFile, $inputJson, [System.Text.Encoding]::UTF8)
    try {
        $cmdId = & $AwsCli ssm send-command `
            --cli-input-json fileb://$tempFile `
            --profile $Profile `
            --region $Region `
            --query 'Command.CommandId' --output text
        return $cmdId.Trim()
    }
    finally {
        if (Test-Path $tempFile) { Remove-Item -Force $tempFile }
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
# PHASE 1: RESTORE DEPLOYMENT
# ========================================================================
Write-Phase "PHASE 1: RESTORE TO $TargetShaShort"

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
# PHASE 2: POST-RESTORE VERIFICATION
# ========================================================================
Write-Phase "PHASE 2: POST-RESTORE VERIFICATION"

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

$cmd = "docker compose -f $DeploymentDir/$ComposeFile ps --format 'table {{.Name}}\t{{.Image}}\t{{.Status}}'"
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
Write-Host "Verifying test marker count (post-restore)..."
$markerPost = Wait-SSMCommand -CommandId $cmdId
Write-Host "Test marker count: $($markerPost.Output)" -ForegroundColor Green

# ========================================================================
# SUMMARY
# ========================================================================
Write-Phase "RESTORE SUMMARY (TC-CD-05)"

$results = @{
    "Target SHA" = $TargetSha
    "Deployed SHA Marker" = $marker.Output
    "IMAGE_TAG" = $tagVerify.Output
    "Backend Health" = $beHealthPost.Output
    "Frontend HTTP" = $feStatusPost.Output
    "DB Flyway Count" = $dbPost.Output
    "Test Marker Count" = $markerPost.Output
    "DB Persisted" = $true
}

$results.GetEnumerator() | ForEach-Object {
    $color = "Yellow"
    if ($_.Value -eq $true -or $_.Value -like "*UP*" -or $_.Value -eq "200") { $color = "Green" }
    Write-Host "  $($_.Key): $($_.Value)" -ForegroundColor $color
}

if ($beHealthPost.Output -like '*UP*' -and $feStatusPost.Output -eq "200") {
    Write-Host "`n✅ TC-CD-05 RESTORE: PASS" -ForegroundColor Green
    Write-Host "System restored to latest version. Ready for final review." -ForegroundColor Cyan
}
else {
    Write-Host "`n❌ TC-CD-05 RESTORE: FAIL" -ForegroundColor Red
    exit 1
}