# CI/CD Pipeline (Jenkins + EKS + Ansible + CloudWatch)

## Overview
This project demonstrates a fully automated CI/CD pipeline using Jenkins, Docker, Kubernetes (EKS), and Ansible on AWS.

## Features
- Automated build, test, and deployment pipeline
- Zero-downtime Kubernetes rolling updates
- Infrastructure provisioning via Ansible
- AWS CloudWatch integration for monitoring

## Tools & Technologies
Jenkins | Docker | Kubernetes (EKS) | Ansible | AWS EC2 | CloudWatch | Python Flask | Linux

## Project Flow
1. Developer pushes code to GitHub.
2. Jenkins triggers CI/CD pipeline.
3. Docker image is built and pushed to DockerHub.
4. Ansible configures EC2 nodes.
5. Kubernetes (EKS) deploys updated containers.
6. AWS CloudWatch monitors performance.

