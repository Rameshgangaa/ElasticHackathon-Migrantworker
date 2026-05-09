# AWS Deployment Instructions

## Prerequisites

1. AWS CLI configured with appropriate permissions
2. Terraform installed (v1.5.0+)
3. Docker installed for building images

## Deployment Steps

### 1. Initialize Terraform

```bash
cd infra/terraform
terraform init
```

### 2. Plan Deployment

```bash
terraform plan -var-file=terraform.tfvars
```

### 3. Apply Deployment

```bash
terraform apply -var-file=terraform.tfvars
```

### 4. Build and Push Docker Images

```bash
# Build images
docker build -t worker-rights-backend ./apps/backend
docker build -t worker-rights-frontend ./apps/frontend

# Tag and push to ECR (replace with your ECR repo)
aws ecr get-login-password --region ap-south-1 | docker login --username AWS --password-stdin <account>.dkr.ecr.ap-south-1.amazonaws.com
docker tag worker-rights-backend:latest <account>.dkr.ecr.ap-south-1.amazonaws.com/worker-rights-backend:latest
docker tag worker-rights-frontend:latest <account>.dkr.ecr.ap-south-1.amazonaws.com/worker-rights-frontend:latest
docker push <account>.dkr.ecr.ap-south-1.amazonaws.com/worker-rights-backend:latest
docker push <account>.dkr.ecr.ap-south-1.amazonaws.com/worker-rights-frontend:latest
```

### 5. Configure Environment Variables

Set the following environment variables on your EC2 instance:

```bash
export JWT_SECRET="your-secure-jwt-secret"
export BEDROCK_ENDPOINT="https://bedrock.ap-south-1.amazonaws.com"
export BEDROCK_API_KEY="your-bedrock-api-key"
export BEDROCK_MODEL="worker-rights-bedrock-model"
export JINA_API_URL="https://api.jina.ai"
export JINA_API_KEY="your-jina-api-key"
export ELASTICSEARCH_HOSTS="http://localhost:9200"
export ES_INDEX="worker_rights_documents"
export LABOUR_OFFICE_CONTACT="Bengaluru Labour Office: 080-2297-7044"
```

### 6. Run Services on EC2

```bash
# Install Docker and Docker Compose on EC2
sudo yum update -y
sudo amazon-linux-extras install docker
sudo service docker start
sudo usermod -a -G docker ec2-user

# Clone repository and run
git clone <your-repo-url>
cd worker-rights-agent
docker compose up -d
```

### 7. Ingest Initial Documents

```bash
# Run ingestion script
docker exec -it worker-rights-agent-backend-1 python ingest_documents.py
```

## Security Considerations

- Use AWS Secrets Manager for sensitive environment variables
- Enable CloudTrail for audit logging
- Configure VPC security groups to restrict access
- Use AWS Certificate Manager for TLS certificates
- Enable AWS WAF for additional protection

## Monitoring

- Set up CloudWatch alarms for EC2 metrics
- Configure ELB access logs
- Use AWS X-Ray for distributed tracing
