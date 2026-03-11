![Infrastructure Architecture](./architecture.jpg)

# Infrastructure Deployment

This directory contains the necessary files to deploy the infrastructure for the GenAI App on AWS using Terraform. The infrastructure includes:

- An EKS cluster to run the application
- A VPC with the necessary subnets and security groups
- ECR repositories for storing the application images
- IAM roles are created within the EKS module.

> [!NOTE]
> Before deploying the infrastructure, install Terraform and configure your AWS credentials. Then you need to update the providers block in the `main.tf` file with your AWS region and profile.

```terraform
provider "aws" {
  region  = "us-west-2"
  profile = "default"
}
```

To deploy the infrastructure, run the following commands in the terminal:

```bash
terraform init
terraform plan
terraform apply
```

For Kubernetes setup and application deployment, see [`kubernetes/README.md`](kubernetes/README.md).
