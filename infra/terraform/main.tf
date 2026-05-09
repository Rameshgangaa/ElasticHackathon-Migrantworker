terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = ">= 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

variable "aws_region" {
  type    = string
  default = "ap-south-1"
}

variable "project_name" {
  type    = string
  default = "worker-rights-agent"
}

resource "aws_ec2_instance" "app_server" {
  ami           = "ami-0c55b159cbfafe1f0" # replace with latest Amazon Linux 2 in ap-south-1
  instance_type = "t3.small"
  tags = {
    Name = "${var.project_name}-app"
  }
}

output "ec2_public_ip" {
  value = aws_ec2_instance.app_server.public_ip
}
