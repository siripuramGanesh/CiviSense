terraform {
  required_version = ">= 1.6.0"
  required_providers { aws = { source = "hashicorp/aws", version = ">= 5.0" } }
}
provider "aws" { region = var.region }

module "ecr" {
  source = "terraform-aws-modules/ecr/aws"
  name   = "civisense"
}

module "eks" {
  source          = "terraform-aws-modules/eks/aws"
  cluster_name    = "civisense-eks"
  cluster_version = "1.30"
  vpc_id          = var.vpc_id
  subnet_ids      = var.subnet_ids
}
