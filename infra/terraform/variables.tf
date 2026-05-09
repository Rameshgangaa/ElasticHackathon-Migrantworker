variable "aws_region" {
  description = "AWS region for deployment"
  type        = string
  default     = "ap-south-1"
}

variable "project_name" {
  description = "Project name used for resource tags"
  type        = string
  default     = "worker-rights-agent"
}

variable "instance_type" {
  description = "EC2 instance type for the application server"
  type        = string
  default     = "t3.small"
}

variable "ami_id" {
  description = "AMI ID for EC2 instance; replace with latest Amazon Linux 2"
  type        = string
  default     = "ami-0c55b159cbfafe1f0"
}
