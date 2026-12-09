<#
.SYNOPSIS
    Step 15 TC-CD-06: Database Data Persistence Verification
.DESCRIPTION
    Checks PostgreSQL data before/after deployment to verify persistence.
.NOTES
    Run as: .\scripts\step15-db-check.ps1
#>

param(
    [string]$Profile = "hrm-demo-user",
    [string]$Region = "ap-northeast-1",
    [string]$InstanceId = "i-00f6f2048fad68aa4",
    [string]$DeploymentDir = "/opt/hrm"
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
    param([string]$CommandId, [int]$MaxAttempts = 10, [int]$IntervalSec = 5)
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
    throw "SSM Command $CommandId timed out"
}

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "  TC-CD-06: DATABASE PERSISTENCE CHECK" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan

# Check Flyway history table exists
$cmd = 'docker exec hrm-demo-db-1 psql -U hrm_demo -d hrm_demo -c "SELECT 1 FROM flyway_schema_history LIMIT 1"'
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Checking Flyway migration table..."
$result = Wait-SSMCommand -CommandId $cmdId
Write-Host "Flyway table accessible: $($result.Output)" -ForegroundColor Green

# Create test_marker table if not exists, then insert
$cmd = 'docker exec hrm-demo-db-1 psql -U hrm_demo -d hrm_demo -c "CREATE TABLE IF NOT EXISTS test_marker (id SERIAL PRIMARY KEY, note TEXT, created_at TIMESTAMP DEFAULT NOW()); INSERT INTO test_marker (note) VALUES (''Step15 baseline'')"'
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Creating test_marker table and inserting baseline..."
$result = Wait-SSMCommand -CommandId $cmdId
Write-Host "Table/Insert result: $($result.Output)" -ForegroundColor Green

# Verify test_marker count
$cmd = 'docker exec hrm-demo-db-1 psql -U hrm_demo -d hrm_demo -c "SELECT count(*) FROM test_marker"'
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Checking test marker count..."
$result = Wait-SSMCommand -CommandId $cmdId
Write-Host "Test marker count: $($result.Output)" -ForegroundColor Green

# Verify DB volume mount
$cmd = 'ls -la /data/pg_data/ | head -5'
$cmdId = Send-SSMCommand -Command $cmd
Write-Host "Verifying DB volume mount..."
$result = Wait-SSMCommand -CommandId $cmdId
Write-Host "Volume contents:`n$($result.Output)" -ForegroundColor Green

Write-Host "`n✅ TC-CD-06 DB BASELINE: COMPLETE" -ForegroundColor Green
Write-Host "Run this script again after rollback/restore to verify data persisted." -ForegroundColor Cyan