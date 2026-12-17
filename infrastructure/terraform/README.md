# Terraform Infrastructure

Infrastructure as Code for AWS and Databricks.

## Modules

- networking: AWS VPC, subnets and security groups
- storage: S3 storage and IAM permissions
- databricks_workspace: Databricks workspaces
- unity_catalog: Unity Catalog metastore and catalogs

## Environments

- dev: Development environment
- prod: Production environment

## Deployment

Each environment has an independent Terraform configuration
and state.
