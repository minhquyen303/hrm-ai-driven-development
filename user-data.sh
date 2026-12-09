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