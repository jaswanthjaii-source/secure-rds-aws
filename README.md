# secure-rds-aws
# Secure RDS Notes on AWS

A small notes app using a private MySQL RDS database.

## Built with
- VPC with public and private subnets
- EC2 (Flask app) and RDS MySQL 8.4
- IAM database authentication (no password in code)
- TLS connections
- Master password in Secrets Manager
- Point-in-time restore tested (deleted row recovered)

## Limitation
Single-AZ only: Multi-AZ was not available on my account.
