# AWS INFRASTRUCTURE SETUP — EXECUTION PLAN (Step 12)

## A. AWS Account & Cost Verification

| Item | Status / Action Required |
|------|--------------------------|
| **AWS CLI** | ❌ Not installed. **Human must install** (`winget install Amazon.AWSCLIV2` or download from AWS) OR use **AWS Console** for all steps. |
| **AWS Credentials** | ❌ No `~/.aws/credentials` or `config`. **Human must configure** via `aws configure` (Access Key + Secret) OR use IAM Role/SSO if in corporate env. |
| **Target Account** | ❓ **Human must confirm**: Target AWS Account ID and Region (`ap-northeast-1`). |
| **Permissions** | ❓ **Human must verify**: Current IAM user/role has `EC2FullAccess`, `IAMFullAccess`, `ECRFullAccess`, `SSMFullAccess`, `CloudWatchFullAccess`, `BudgetsFullAccess`, `KMSReadOnly` (for Parameter Store encryption). If not, request admin to grant. |
| **Free Tier / Credits** | ✅ **Confirmed**: AWS Free Tier Credit $100, Used $0, Available $100, Expires 2027/10/20. **Account Plan**: Basic Support (Free). No auto-upgrade. |
| **Monthly Budget** | **Updated**: **$20/month** alert threshold (Human Approved). Alerts at 25% ($5), 50% ($10), 80% ($16), 100% ($20). |
| **Cost Estimate** | Practice (EC2 only when needed, ~8h/day × 20 days): **~$11.35/month** (no Elastic IP). Target demo total: $5–10. |

---

## B. Existing Resources to Reuse (Verify Before Creating)

| Resource | Check Method | Expected |
|----------|--------------|----------|
| Default VPC | AWS Console → VPC → Your VPCs | `vpc-xxxxxx` (default, CIDR 172.31.0.0/16) |
| Public Subnets | AWS Console → VPC → Subnets | 2+ subnets in `ap-northeast-1a`, `ap-northeast-1c` |
| Internet Gateway | AWS Console → VPC → Internet Gateways | Attached to default VPC |
| Route Table (Public) | AWS Console → VPC → Route Tables | `0.0.0.0/0` → IGW |
| AWS Managed KMS Key | AWS Console → KMS → Customer managed keys | `aws/ebs` (for EBS encryption), `aws/ssm` (for Parameter Store) |

> **Action**: Human to verify above exist. If missing, **STOP** and request admin.

---

## C. New Resources to Create

| # | Resource | Name / Identifier | Key Configuration |
|---|----------|-------------------|-------------------|
| 1 | **IAM Role** | `hrm-demo-ec2-role` | Trust: `ec2.amazonaws.com`; Policies: `AmazonSSMManagedInstanceCore` + custom ECR Pull + Parameter Store (exact ARNs) + KMS Decrypt |
| 2 | **Instance Profile** | `hrm-demo-ec2-profile` | Attached to `hrm-demo-ec2-role` |
| 3 | **Security Group** | `hrm-demo-sg` | **No inbound rules**; Outbound: 443 to SSM/ECR/S3/Parameter Store/CloudWatch service endpoints |
| 4 | **EC2 Instance** | `hrm-demo` | t3.medium, AL2023, x86_64, EBS gp3 30 GB encrypted, IMDSv2 required, **Public IP (auto-assigned, no Elastic IP)**, IAM Profile, SG, User Data (Docker + Compose + `/data/pg_data` + repo clone) |
| 5 | **ECR Repo (Frontend)** | `hrm-frontend` | Private, lifecycle: keep last 10 images, AES-256 encryption |
| 6 | **ECR Repo (Backend)** | `hrm-backend` | Private, lifecycle: keep last 10 images, AES-256 encryption |
| 7 | **Parameter Store** | `/hrm/demo/db_password` | SecureString, AWS managed KMS (`aws/ssm`) |
| 8 | **Parameter Store** | `/hrm/demo/jwt_secret` | SecureString, AWS managed KMS (`aws/ssm`) |
| 9 | **AWS Budget** | `hrm-demo-budget` | Monthly cost budget **$20**, alerts at 25%/50%/80%/100% to email (Human to provide) |

---

## D. Detailed Execution Plan

### Phase 1: Prerequisites (Human Action Required)

| Action | Command / Method | Human Confirmation |
|--------|------------------|-------------------|
| Install AWS CLI v2 | `winget install Amazon.AWSCLIV2` (Windows) or download installer | ⬜ Pending |
| Configure AWS Credentials | `aws configure` — enter Access Key ID, Secret Access Key, Region `ap-northeast-1`, Output `json` | ⬜ Pending |
| Verify Identity | `aws sts get-caller-identity` | ⬜ Account ID confirmed |
| Verify Region | `aws configure get region` → `ap-northeast-1` | ⬜ Confirmed |
| Verify Permissions | `aws iam simulate-principal-policy --policy-source-arn <your-user-arn> --action-names ec2:RunInstances iam:CreateRole ecr:CreateRepository ssm:PutParameter budgets:CreateBudget` | ⬜ All allowed |
| Confirm Free Tier Credit | Verify $100 credit, expires 2027/10/20, Basic Support plan | ⬜ Confirmed |
| Provide Budget Alert Email | Email for $20/month budget notifications (25%/50%/80%/100%) | ⬜ Provided |

---

### Phase 2: IAM Role & Instance Profile

| # | Action | AWS CLI Command | Validation |
|---|--------|-----------------|------------|
| 2.1 | Create trust policy JSON | Save as `trust-policy.json` | File exists |
| 2.2 | Create IAM Role | `aws iam create-role --role-name hrm-demo-ec2-role --assume-role-policy-document file://trust-policy.json` | Role ARN returned |
| 2.3 | Attach AWS Managed Policy | `aws iam attach-role-policy --role-name hrm-demo-ec2-role --policy-arn arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore` | Success |
| 2.4 | Create Custom Policy (ECR Pull + Parameter Store + KMS) | Save as `ec2-custom-policy.json` → `aws iam put-role-policy --role-name hrm-demo-ec2-role --policy-name HRMEC2CustomPolicy --policy-document file://ec2-custom-policy.json` | Policy attached |
| 2.5 | Create Instance Profile | `aws iam create-instance-profile --instance-profile-name hrm-demo-ec2-profile` | Profile ARN returned |
| 2.6 | Add Role to Instance Profile | `aws iam add-role-to-instance-profile --instance-profile-name hrm-demo-ec2-profile --role-name hrm-demo-ec2-role` | Success |

**trust-policy.json:**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": { "Service": "ec2.amazonaws.com" },
      "Action": "sts:AssumeRole"
    }
  ]
}
```

**ec2-custom-policy.json** (replace `<ACCOUNT_ID>` and `<KMS_KEY_ID>` after Parameter Store creation):
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ECRPull",
      "Effect": "Allow",
      "Action": [
        "ecr:GetDownloadUrlForLayer",
        "ecr:BatchGetImage",
        "ecr:BatchCheckLayerAvailability",
        "ecr:GetAuthorizationToken"
      ],
      "Resource": "*"
    },
    {
      "Sid": "ParameterStoreRead",
      "Effect": "Allow",
      "Action": ["ssm:GetParameters"],
      "Resource": [
        "arn:aws:ssm:ap-northeast-1:<ACCOUNT_ID>:parameter/hrm/demo/db_password",
        "arn:aws:ssm:ap-northeast-1:<ACCOUNT_ID>:parameter/hrm/demo/jwt_secret"
      ]
    },
    {
      "Sid": "KMSDecrypt",
      "Effect": "Allow",
      "Action": ["kms:Decrypt"],
      "Resource": "arn:aws:kms:ap-northeast-1:<ACCOUNT_ID>:key/<KMS_KEY_ID>"
    }
  ]
}
```

---

### Phase 3: Security Group

| # | Action | AWS CLI Command | Validation |
|---|--------|-----------------|------------|
| 3.1 | Get Default VPC ID | `aws ec2 describe-vpcs --filters Name=isDefault,Values=true --query 'Vpcs[0].VpcId' --output text` | VPC ID captured |
| 3.2 | Create SG | `aws ec2 create-security-group --group-name hrm-demo-sg --description "HRM Demo EC2 - SSM only, no inbound" --vpc-id <VPC_ID>` | SG ID returned |
| 3.3 | Remove default inbound rule (SG allows all inbound from itself by default) | `aws ec2 revoke-security-group-ingress --group-id <SG_ID> --ip-permissions '[{"IpProtocol":"-1","UserIdGroupPairs":[{"GroupId":"<SG_ID>"}]}]'` | No inbound rules |
| 3.4 | Add Outbound to SSM endpoints | `aws ec2 authorize-security-group-egress --group-id <SG_ID> --ip-permissions '[{"IpProtocol":"tcp","FromPort":443,"ToPort":443,"IpRanges":[{"CidrIp":"0.0.0.0/0","Description":"SSM/ECR/S3/ParameterStore/CloudWatch HTTPS"}]}]'` | Outbound 443 allowed |

> **Note**: For production, restrict outbound to specific AWS service endpoint CIDRs. For Demo, 0.0.0.0/0:443 is acceptable per architecture design.

---

### Phase 4: ECR Repositories

| # | Action | AWS CLI Command | Validation |
|---|--------|-----------------|------------|
| 4.1 | Create Frontend Repo | `aws ecr create-repository --repository-name hrm-frontend --image-scanning-configuration scanOnPush=true --encryption-configuration encryptionType=AES256` | Repo URI returned |
| 4.2 | Create Backend Repo | `aws ecr create-repository --repository-name hrm-backend --image-scanning-configuration scanOnPush=true --encryption-configuration encryptionType=AES256` | Repo URI returned |
| 4.3 | Set Lifecycle Policy (keep 10) | `aws ecr put-lifecycle-policy --repository-name hrm-frontend --lifecycle-policy-text '{"rules":[{"rulePriority":1,"description":"Keep last 10","selection":{"tagStatus":"any","countType":"imageCountMoreThan","countNumber":10},"action":{"type":"expire"}}]}'` | Policy applied |
| 4.4 | Set Lifecycle Policy (keep 10) | `aws ecr put-lifecycle-policy --repository-name hrm-backend --lifecycle-policy-text '{"rules":[{"rulePriority":1,"description":"Keep last 10","selection":{"tagStatus":"any","countType":"imageCountMoreThan","countNumber":10},"action":{"type":"expire"}}]}'` | Policy applied |

---

### Phase 5: Parameter Store (SecureString)

| # | Action | AWS CLI Command | Validation |
|---|--------|-----------------|------------|
| 5.1 | Generate DB Password | `openssl rand -base64 32` (Human runs locally) | Password generated |
| 5.2 | Generate JWT Secret | `openssl rand -base64 64` (Human runs locally) | Secret generated |
| 5.3 | Create DB Password Param | `aws ssm put-parameter --name /hrm/demo/db_password --value "<GENERATED_PASSWORD>" --type SecureString --key-id alias/aws/ssm --description "HRM Demo PostgreSQL password"` | Version returned |
| 5.4 | Create JWT Secret Param | `aws ssm put-parameter --name /hrm/demo/jwt_secret --value "<GENERATED_JWT_SECRET>" --type SecureString --key-id alias/aws/ssm --description "HRM Demo JWT signing key (HS256, >=256-bit)"` | Version returned |
| 5.5 | Verify Decrypt Works | `aws ssm get-parameter --name /hrm/demo/db_password --with-decryption` | Plaintext returned |

> **Critical**: Human must securely store generated password/secret. They are **only** in Parameter Store after this.

---

### Phase 6: EC2 Instance Launch

| # | Action | AWS CLI Command | Validation |
|---|--------|-----------------|------------|
| 6.1 | Get Latest AL2023 AMI | `aws ec2 describe-images --owners amazon --filters "Name=name,Values=al2023-ami-2023.*-x86_64" "Name=state,Values=available" --query 'sort_by(Images, &CreationDate)[-1].ImageId' --output text` | AMI ID captured |
| 6.2 | Get Default Subnet | `aws ec2 describe-subnets --filters Name=default-for-az,Values=true --query 'Subnets[0].SubnetId' --output text` | Subnet ID captured |
| 6.3 | Prepare User Data | Save as `user-data.sh` (see below) | File exists |
| 6.4 | Launch Instance | `aws ec2 run-instances --image-id <AMI_ID> --instance-type t3.medium --key-name "" --security-group-ids <SG_ID> --subnet-id <SUBNET_ID> --iam-instance-profile Name=hrm-demo-ec2-profile --block-device-mappings '[{"DeviceName":"/dev/xvda","Ebs":{"VolumeSize":30,"VolumeType":"gp3","Encrypted":true,"DeleteOnTermination":true}}]' --metadata-options 'HttpTokens=required,HttpEndpoint=enabled' --tag-specifications 'ResourceType=instance,Tags=[{Key=Name,Value=hrm-demo},{Key=Project,Value=HRM},{Key=Environment,Value=Demo}]' --user-data file://user-data.sh` | Instance ID returned |
| 6.5 | Wait for Status Checks | `aws ec2 wait instance-status-ok --instance-ids <INSTANCE_ID>` | 2/2 checks passed |
| 6.6 | Verify SSM Managed | `aws ssm describe-instance-information --filters Key=InstanceIds,Values=<INSTANCE_ID>` | PlatformType: Linux, PingStatus: Online |

**user-data.sh** (Base64 encoded for CLI, or paste in Console):
```bash
#!/bin/bash
set -euo pipefail

# Update packages
dnf update -y

# Install Docker Engine
dnf config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo
dnf install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin

# Start and enable Docker
systemctl start docker
systemctl enable docker

# Add ec2-user to docker group
usermod -aG docker ec2-user

# Create PostgreSQL data directory with correct ownership (postgres UID=999)
mkdir -p /data/pg_data
chown 999:999 /data/pg_data

# Clone repository (for compose.demo.yml and deploy.sh)
cd /home/ec2-user
git clone https://github.com/minhquyen303/hrm-ai-driven-development.git hrm-repo
chown -R ec2-user:ec2-user hrm-repo

# Verify Docker
docker version
docker compose version

# Signal completion
/opt/aws/bin/cfn-signal -e $? --stack ${AWS::StackName} --resource EC2Instance --region ${AWS::Region} 2>/dev/null || true
```

> **Note**: User Data runs as root. Docker group change requires re-login; SSM sessions will have docker access.

---

### Phase 7: IMDSv2 Enforcement (Verify)

| # | Action | Command | Validation |
|---|--------|---------|------------|
| 7.1 | Verify IMDSv2 Required | `aws ec2 describe-instances --instance-ids <INSTANCE_ID> --query 'Reservations[0].Instances[0].MetadataOptions.HttpTokens' --output text` | Returns `required` |

---

### Phase 8: AWS Budget Alert

| # | Action | AWS CLI Command | Validation |
|---|--------|-----------------|------------|
| 8.1 | Create Budget | `aws budgets create-budget --account-id <ACCOUNT_ID> --budget '{"BudgetName":"hrm-demo-budget","BudgetLimit":{"Amount":"20","Unit":"USD"},"TimeUnit":"MONTHLY","BudgetType":"COST","CostFilters":{}}'` | Budget created |
| 8.2 | Add Notification (25%) | `aws budgets create-notification --account-id <ACCOUNT_ID> --budget-name hrm-demo-budget --notification '{"NotificationType":"ACTUAL","ComparisonOperator":"GREATER_THAN","Threshold":25,"ThresholdType":"PERCENTAGE"}' --subscribers '[{"SubscriptionType":"EMAIL","Address":"<HUMAN_EMAIL>"}]'` | Alert configured |
| 8.3 | Add Notification (50%) | `aws budgets create-notification --account-id <ACCOUNT_ID> --budget-name hrm-demo-budget --notification '{"NotificationType":"ACTUAL","ComparisonOperator":"GREATER_THAN","Threshold":50,"ThresholdType":"PERCENTAGE"}' --subscribers '[{"SubscriptionType":"EMAIL","Address":"<HUMAN_EMAIL>"}]'` | Alert configured |
| 8.4 | Add Notification (80%) | `aws budgets create-notification --account-id <ACCOUNT_ID> --budget-name hrm-demo-budget --notification '{"NotificationType":"ACTUAL","ComparisonOperator":"GREATER_THAN","Threshold":80,"ThresholdType":"PERCENTAGE"}' --subscribers '[{"SubscriptionType":"EMAIL","Address":"<HUMAN_EMAIL>"}]'` | Alert configured |
| 8.5 | Add Notification (100%) | `aws budgets create-notification --account-id <ACCOUNT_ID> --budget-name hrm-demo-budget --notification '{"NotificationType":"ACTUAL","ComparisonOperator":"GREATER_THAN","Threshold":100,"ThresholdType":"PERCENTAGE"}' --subscribers '[{"SubscriptionType":"EMAIL","Address":"<HUMAN_EMAIL>"}]'` | Alert configured |

> **Human must provide**: Email address for budget alerts.
> **Note**: Tracking cost **before** credit deduction (actual spend). Credit will cover up to $100.

---

### Phase 9: Validation & Self-Check

| Check | Expected | Command / Method |
|-------|----------|------------------|
| EC2 State | `running` | `aws ec2 describe-instances --instance-ids <INSTANCE_ID> --query 'Reservations[0].Instances[0].State.Name'` |
| Status Checks | 2/2 passed | `aws ec2 describe-instance-status --instance-ids <INSTANCE_ID>` |
| SSM Managed | `Online` | `aws ssm describe-instance-information --filters Key=InstanceIds,Values=<INSTANCE_ID>` |
| SSM Session | Connects | `aws ssm start-session --target <INSTANCE_ID>` (type `exit` to leave) |
| Docker Installed | Version output | SSM: `docker version` |
| Docker Compose v2 | Version output | SSM: `docker compose version` |
| `/data/pg_data` exists | Directory owned by 999:999 | SSM: `ls -ld /data/pg_data` |
| Repo Cloned | Directory exists | SSM: `ls -la /home/ec2-user/hrm-repo` |
| ECR Repos Exist | 2 repos | `aws ecr describe-repositories --repository-names hrm-frontend hrm-backend` |
| Parameter Store | 2 SecureStrings | `aws ssm describe-parameters --parameter-filters Key=Name,Option=BeginsWith,Values=/hrm/demo/` |
| Budget Exists | Budget active | `aws budgets describe-budgets --account-id <ACCOUNT_ID>` |
| IMDSv2 Enforced | `required` | `aws ec2 describe-instances --instance-ids <INSTANCE_ID> --query 'Reservations[0].Instances[0].MetadataOptions.HttpTokens'` |
| Security Group | No inbound, outbound 443 | `aws ec2 describe-security-groups --group-ids <SG_ID>` |

---

## E. Cost Summary

| Component | Continuous (730h) | Practice Mode (8h/day × 20 days) |
|-----------|-------------------|----------------------------------|
| EC2 t3.medium | $30.40 | $8.35 |
| EBS gp3 30 GB | $2.40 | $2.40 |
| Public IPv4 (auto-assigned, **no Elastic IP**) | $0.00 | $0.00 |
| ECR Storage (~2 GB) | $0.20 | $0.20 |
| Data Transfer (10 GB) | $0.90 | $0.25 |
| CloudWatch Logs (1 GB, **limit retention to 1 day**) | $0.15 | $0.15 |
| **Total** | **~$34.05/month** | **~$11.35/month** |

**Budget Alert**: $20/month (alerts at 25%=$5, 50%=$10, 80%=$16, 100%=$20)

**Cost Optimization (Manual - Required for Demo)**:
- **Only start EC2 when actively testing**: `aws ec2 start-instances --instance-ids <INSTANCE_ID>`
- **Stop EC2 immediately after testing**: `aws ec2 stop-instances --instance-ids <INSTANCE_ID>`
- **No Elastic IP** — uses auto-assigned public IP (released on stop, new on start)
- **Limit CloudWatch Logs retention**: 1 day (set via `aws logs put-retention-policy`)
- **Monitor CPU credits**: t3.medium earns 24 credits/hour; baseline 20% = ~0.4 vCPU. Avoid sustained high CPU.
- **Target demo cost**: $5–10 total (covered by $100 credit)

---

## F. Cleanup Plan (If Creation Fails)

| Failure Point | Cleanup Actions |
|---------------|-----------------|
| IAM Role created | `aws iam remove-role-from-instance-profile --instance-profile-name hrm-demo-ec2-profile --role-name hrm-demo-ec2-role` → `aws iam delete-instance-profile --instance-profile-name hrm-demo-ec2-profile` → `aws iam delete-role-policy --role-name hrm-demo-ec2-role --policy-name HRMEC2CustomPolicy` → `aws iam detach-role-policy --role-name hrm-demo-ec2-role --policy-arn arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore` → `aws iam delete-role --role-name hrm-demo-ec2-role` |
| SG Created | `aws ec2 delete-security-group --group-id <SG_ID>` |
| ECR Repos Created | `aws ecr delete-repository --repository-name hrm-frontend --force` → `aws ec2 delete-repository --repository-name hrm-backend --force` |
| Parameter Store | `aws ssm delete-parameter --name /hrm/demo/db_password` → `aws ssm delete-parameter --name /hrm/demo/jwt_secret` |
| EC2 Launched | `aws ec2 terminate-instances --instance-ids <INSTANCE_ID>` (wait for termination) |
| Budget Created | `aws budgets delete-budget --account-id <ACCOUNT_ID> --budget-name hrm-demo-budget` |

---

## F2. Cleanup Checklist (After Demo Completes — **Requires Human Approval Before Execution**)

| # | Resource | Cleanup Command | Notes |
|---|----------|-----------------|-------|
| 1 | EC2 Instance | `aws ec2 terminate-instances --instance-ids <INSTANCE_ID>` | Wait for termination; EBS volume deleted (DeleteOnTermination=true) |
| 2 | EBS Snapshots (if any) | `aws ec2 describe-snapshots --owner-ids self --filters Name=description,Values=*hrm-demo*` → `aws ec2 delete-snapshot --snapshot-id <SNAP_ID>` | Only if manual snapshots created |
| 3 | ECR Images | `aws ecr batch-delete-image --repository-name hrm-frontend --image-ids imageTag=<TAG>` (repeat for all tags) | Or delete entire repo below |
| 4 | ECR Repositories | `aws ecr delete-repository --repository-name hrm-frontend --force` → `aws ecr delete-repository --repository-name hrm-backend --force` | Deletes all images |
| 5 | Parameter Store | `aws ssm delete-parameter --name /hrm/demo/db_password` → `aws ssm delete-parameter --name /hrm/demo/jwt_secret` | SecureStrings deleted |
| 6 | KMS Key | **N/A** — Uses AWS managed keys (`aws/ebs`, `aws/ssm`). No customer-managed key to clean up. | |
| 7 | CloudWatch Log Groups | `aws logs delete-log-group --log-group-name /aws/ec2/hrm-demo` (if created) | Also delete any custom log groups |
| 8 | Security Group | `aws ec2 delete-security-group --group-id <SG_ID>` | After EC2 terminated |
| 9 | IAM Instance Profile | `aws iam remove-role-from-instance-profile --instance-profile-name hrm-demo-ec2-profile --role-name hrm-demo-ec2-role` → `aws iam delete-instance-profile --instance-profile-name hrm-demo-ec2-profile` | |
| 10 | IAM Role | `aws iam delete-role-policy --role-name hrm-demo-ec2-role --policy-name HRMEC2CustomPolicy` → `aws iam detach-role-policy --role-name hrm-demo-ec2-role --policy-arn arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore` → `aws iam delete-role --role-name hrm-demo-ec2-role` | |
| 11 | AWS Budget | `aws budgets delete-budget --account-id <ACCOUNT_ID> --budget-name hrm-demo-budget` | |
| 12 | CloudWatch Log Retention Policies | `aws logs put-retention-policy --log-group-name <GROUP> --retention-in-days 1` (reset if changed) | Optional |

> **Requirement**: Human Approval required before executing any cleanup. Run `aws sts get-caller-identity` to confirm account before destructive actions.

---

## G. Information Human Must Confirm/Provide

| Item | Required? | Notes |
|------|-----------|-------|
| AWS Account ID | ✅ Yes | From `aws sts get-caller-identity` |
| AWS Region | ✅ Yes | Must be `ap-northeast-1` |
| IAM User Permissions | ✅ Yes | Must have admin-like perms for resource creation |
| Budget Alert Email | ✅ Yes | For $20/month budget notification (25%/50%/80%/100%) |
| DB Password | ⬜ Optional | If not provided, will **auto-generate** via `openssl rand -base64 32` |
| JWT Secret | ⬜ Optional | If not provided, will **auto-generate** via `openssl rand -base64 64` (≥256-bit for HS256) |
| GitHub Repo URL | ✅ Yes | `https://github.com/minhquyen303/hrm-ai-driven-development.git` (public repo, no token needed) |
| Confirm Free Tier Credit | ✅ Yes | $100 credit, expires 2027/10/20, Basic Support plan confirmed |
| Confirm Budget $20/month | ✅ Yes | Alerts at 25%/50%/80%/100% |
| Confirm No Elastic IP | ✅ Yes | Use auto-assigned public IP only |
| Confirm Manual EC2 Start/Stop | ✅ Yes | Only run EC2 during active testing |

---

## H. Execution Order Summary

```
1. [Human] Install AWS CLI + Configure Credentials + Verify Permissions
2. [Human] Confirm Account ID, Region, Budget Email, Repo URL, Free Tier Credit, Budget $20, No Elastic IP, Manual EC2 Start/Stop
3. [Execute] Create IAM Role + Instance Profile + Custom Policy
4. [Execute] Create Security Group (no inbound, outbound 443)
5. [Execute] Create ECR Repos (hrm-frontend, hrm-backend) + Lifecycle (keep 10)
6. [Execute] Create Parameter Store SecureStrings (db_password, jwt_secret) — auto-generate if not provided
7. [Execute] Update IAM Custom Policy with actual Parameter Store ARNs + KMS Key ARN
8. [Execute] Launch EC2 (t3.medium, AL2023, User Data, IMDSv2, Encrypted EBS, **auto-assigned public IP, no Elastic IP**)
9. [Execute] Wait for Status Checks + SSM Managed Online
10. [Execute] Create Budget Alert ($20/month, alerts at 25%/50%/80%/100%)
11. [Validate] All Self-Checks in Phase 9 PASS
12. [Human] **Only start EC2 when actively testing; stop immediately after**
```

---

## I. Approval Request

**Execution Plan Updated per Human Conditional Approval.**

**Current Status**: Phase 1 (Prerequisites) — **Waiting for Human to complete AWS CLI setup and provide confirmations.**

**Required from Human before proceeding:**
1. Install AWS CLI v2 (`winget install Amazon.AWSCLIV2`)
2. Configure credentials (`aws configure`)
3. Verify identity and permissions (`aws sts get-caller-identity`, `aws iam simulate-principal-policy...`)
4. Provide Budget Alert Email
5. Confirm all items in Section G (Table above)

Once Phase 1 is complete, we will proceed with Phases 2–11 automatically.