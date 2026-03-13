# Amazon Web Services (AWS)

Amazon Web Services (AWS) is a comprehensive cloud computing platform offering over 200 fully-featured services from data centers globally. This documentation provides a structured guide to AWS concepts, services, and practical implementations.

## Table of Contents
- [Getting Started](#getting-started)
- [AWS CLI Setup](#aws-cli-setup)
- [Core Services](#core-services)
- [Projects & Implementations](#projects--implementations)
- [Best Practices](#best-practices)
- [Certification Path](#certification-path)
- [Learning Roadmap](#learning-roadmap)

## Getting Started

### What is AWS?
AWS is Amazon's cloud platform offering services such as compute, storage, databases, networking, analytics, machine learning, security, and more. It provides flexible, reliable, scalable, and cost-effective solutions for businesses of all sizes.

### Key Concepts
- **Regions & Availability Zones**: Geographic locations with multiple isolated data centers
- **Global Infrastructure**: Edge locations, regional caches, and global network
- **AWS Account**: Your central identity for accessing AWS services
- **Service Models**: IaaS, PaaS, SaaS offerings across the platform

## AWS CLI Setup

The AWS Command Line Interface (CLI) enables you to interact with AWS services using commands in your command-line shell.

### Installation
```bash
# For macOS (using Homebrew)
brew install awscli

# For Linux (Debian/Ubuntu)
sudo apt-get update
sudo apt-get install awscli -y

# For Linux (RHEL/CentOS/Fedora)
sudo dnf upgrade -y
sudo dnf update -y
sudo dnf install awscli -y

# Verify installation
aws --version
```

### Configuring AWS CLI

~~~bash
# Interactive configuration
aws configure

# Configure a specific profile
aws configure --profile myprofile

# List configured profiles
aws configure list-profiles
~~~

When prompted, enter:
- AWS Access Key ID
- AWS Secret Access Key
- Default region (e.g., us-east-1, ap-southeast-1)
- Default output format (json, text, or table)

#### Manual Configuration

**Credentials file**:
~~~bash
# Edit credentials file
nano ~/.aws/credentials

# Add your credentials
[default]
aws_access_key_id = YOUR_ACCESS_KEY
aws_secret_access_key = YOUR_SECRET_KEY

# You can also create profiles
[project1]
aws_access_key_id = ANOTHER_ACCESS_KEY
aws_secret_access_key = ANOTHER_SECRET_KEY
~~~

**Config file**:
~~~bash
# Edit config file
nano ~/.aws/config

# Add your configuration
[default]
region = us-east-1
output = json

[profile project1]
region = eu-west-1
output = text
~~~

**Common AWS Regions**:
- us-east-1 (N. Virginia)
- us-east-2 (Ohio)
- us-west-1 (N. California)
- us-west-2 (Oregon)
- eu-west-1 (Ireland)
- eu-central-1 (Frankfurt)
- ap-southeast-1 (Singapore)
- ap-southeast-2 (Sydney)

See detailed CLI documentation in specific service guides.

## Core Services

| Service | Description | Documentation |
|---------|-------------|---------------|
| S3 (Simple Storage Service) | Object storage with industry-leading scalability, availability, and durability | [View](s3.md) |
| EC2 (Elastic Compute Cloud) | Secure and resizable compute capacity in the cloud | Coming soon |
| RDS (Relational Database Service) | Set up, operate, and scale a relational database in the cloud | Coming soon |
| Lambda | Run code without provisioning or managing servers | Coming soon |
| IAM (Identity & Access Management) | Securely control access to AWS services and resources | Coming soon |
| VPC (Virtual Private Cloud) | Provision a logically isolated section of the AWS Cloud | Coming soon |
| SES (Simple Email Service) | Email sending and receiving service | Coming soon |
| LightSail | Easy-to-use virtual private server instances | Coming soon |
| CloudFormation | Infrastructure as Code (IaC) | Coming soon |

## Projects & Implementations

- Automated S3 Backups
- Serverless Web Applications
- High-Availability Architectures
- CI/CD Pipelines with AWS
- Microservices on AWS

## Best Practices

- Security best practices
- Cost optimization strategies
- Performance efficiency
- Operational excellence
- Reliability guidelines

## Certification Path

AWS offers various certification paths for different roles:

1. **Foundational Level**
   - AWS Certified Cloud Practitioner

2. **Associate Level**
   - AWS Solutions Architect - Associate
   - AWS Developer - Associate
   - AWS SysOps Administrator - Associate

3. **Professional Level**
   - AWS Solutions Architect - Professional
   - AWS DevOps Engineer - Professional

4. **Specialty Certifications**
   - Security, Data Analytics, Machine Learning, etc.

## Learning Roadmap

### 1. Cloud Fundamentals
- Cloud computing concepts
- AWS Global Infrastructure
- Service models (IaaS, PaaS, SaaS)
- AWS pricing and account management

### 2. Core AWS Services
- EC2 (Compute)
- S3 (Storage)
- RDS (Databases)
- IAM (Access control)

### 3. Hands-On Projects
- Launch a website using EC2
- Host static website on S3
- Connect EC2 with RDS
- Implement serverless applications

### 4. Networking & Security
- VPC architecture and components
- Subnets, Internet Gateways
- Security Groups vs NACLs
- IAM roles, policies & best practices

### 5. DevOps on AWS
- CodePipeline, CodeBuild, CodeDeploy
- CloudFormation (IaC)
- Elastic Beanstalk
- AWS CDK

### 6. Monitoring & Management
- CloudWatch (monitoring)
- CloudTrail (logging)
- AWS Config
- Trusted Advisor

### 7. Advanced Topics

- Containerization (ECS, EKS)
- Serverless architecture
- Data analytics
- Machine learning services



- EC2 - Computers
- S3 - Storage
- RDS - databases
- Lambda - serverless
- CloudFront - faster websites

