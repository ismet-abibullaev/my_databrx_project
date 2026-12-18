# Hospitality Data Platform

A data engineering project built on Databricks, Python, SQL, and Terraform. The platform is designed to ingest, transform, validate, and analyze hospitality data using the Medallion Architecture.

## Project Overview

The goal of this project is to build a data platform for hospitality analytics, covering four main business entities:

- **Hotels** — hotel information and properties.
- **Customers** — customer information.
- **Bookings** — hotel reservations.
- **Reviews** — customer feedback and ratings.

The platform follows the Medallion Architecture:

- **Bronze** — raw ingested data.
- **Silver** — cleaned, validated, and transformed data.
- **Gold** — business-ready datasets for analytics.

**Current project stage:** project foundation and infrastructure setup. Data ingestion pipelines, transformations, and analytical models are planned.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Data engineering and application logic |
| uv | Python dependency and environment management |
| Databricks Free Edition | Data engineering platform |
| Apache Spark / PySpark | Distributed data processing |
| Unity Catalog | Data governance and organization |
| Delta Lake | Planned storage format |
| SQL | DDL and data transformations |
| Terraform | Infrastructure as Code |
| Databricks Asset Bundles | Databricks resource deployment |
| Ruff | Python linting and formatting |
| pytest | Automated testing |
| GitHub Actions | Continuous Integration |

## Repository Structure

```text
my_databrx_prjct/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── infrastructure/
│   └── terraform/
│       ├── environments/
│       │   ├── dev.tfvars
│       │   └── prod.tfvars
│       ├── providers.tf
│       ├── variables.tf
│       ├── main.tf
│       └── outputs.tf
│
├── resources/
│   └── create_catalog_job.yml
│
├── sql/
│   ├── ddl/
│   │   └── create_catalog.sql
│   ├── transformations/
│   └── quality_checks/
│
├── src/
│   └── my_databrx_prjct/
│       ├── ingestion/
│       ├── transformations/
│       ├── quality/
│       └── utils/
│
├── tests/
│   ├── unit/
│   └── integration/
│
├── fixtures/
│
├── databricks.yml
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## Databricks Infrastructure

The project uses Unity Catalog to organize data assets.

**Catalog:**

```text
hospitality_lab
```

**Development environment:**

```text
hospitality_lab
├── bronze_dev
│   └── raw_files (managed volume)
├── silver_dev
└── gold_dev
```

**Production environment:**

```text
hospitality_lab
├── bronze_prod
│   └── raw_files (managed volume)
├── silver_prod
└── gold_prod
```

The catalog is created separately using Databricks SQL. Terraform manages the schemas and managed volumes inside the existing catalog.

## Infrastructure Deployment

Infrastructure deployment consists of two stages:

1. Create the Unity Catalog catalog using a Databricks SQL Job.
2. Create schemas and managed volumes using Terraform.

### Prerequisites

- Databricks Free Edition workspace.
- Databricks CLI installed and authenticated.
- Databricks CLI profile named `dev`.
- Terraform version 1.5.0 or later.
- An available Databricks SQL Warehouse.
- Python 3.12 and uv for local development.

### Step 1. Create the Unity Catalog Catalog

The catalog creation SQL is stored in:

```text
sql/ddl/create_catalog.sql
```

SQL statement:

```sql
CREATE CATALOG IF NOT EXISTS IDENTIFIER(:catalog)
COMMENT 'Main catalog for the hospitality data platform';
```

The Databricks Job is defined in:

```text
resources/create_catalog_job.yml
```

The catalog name and SQL Warehouse ID are configured as variables in `databricks.yml`.

Validate and deploy the Databricks Bundle from the project root:

```powershell
databricks bundle validate -t dev
databricks bundle deploy -t dev
```

After deployment, run the `create_hospitality_catalog` Job in the Databricks workspace.

Verify that the catalog exists:

```sql
SHOW CATALOGS;
```

The catalog must exist before proceeding with Terraform.

### Step 2. Create Schemas and Managed Volumes with Terraform

Terraform configuration is located in:

```text
infrastructure/terraform/
```

The Terraform provider authenticates using the Databricks CLI profile specified by the `environment` variable.

Navigate to the Terraform directory:

```powershell
cd infrastructure/terraform
```

Initialize Terraform:

```powershell
terraform init
```

Select the development Terraform workspace:

```powershell
terraform workspace select dev
```

If the workspace does not exist, create it:

```powershell
terraform workspace new dev
```

Review the deployment plan:

```powershell
terraform plan -var-file="environments/dev.tfvars"
```

Apply the configuration:

```powershell
terraform apply -var-file="environments/dev.tfvars"
```

Terraform creates:

| Resource | Name |
|---|---|
| Schema | `bronze_dev` |
| Schema | `silver_dev` |
| Schema | `gold_dev` |
| Managed volume | `raw_files` in `bronze_dev` |

The existing `hospitality_lab` catalog is discovered through a Terraform data source and is not created by Terraform.

### Step 3. Production Environment

Production configuration is stored in:

```text
environments/prod.tfvars
```

To deploy production resources:

```powershell
terraform workspace select prod
terraform plan -var-file="environments/prod.tfvars"
terraform apply -var-file="environments/prod.tfvars"
```

The Terraform provider uses the CLI profile named `prod`. This profile must be configured before production deployment.

**Important:** Terraform workspaces isolate Terraform state. They do not create separate Databricks workspaces. Databricks Free Edition provides a single workspace, so development and production currently use separate schemas and Terraform states within the same Databricks workspace.

### Step 4. Verify Infrastructure

Display Terraform outputs:

```powershell
terraform output
```

You can also verify the created schemas and managed volumes in Databricks SQL or Catalog Explorer.

## Local Development

### Prerequisites

- Python 3.12
- uv
- Git
- Databricks CLI

### Install Dependencies

Clone the repository:

```powershell
git clone https://github.com/ismet-abibullaev/my_databrx_project.git
cd my_databrx_prjct
```

Install project dependencies:

```powershell
uv sync --all-groups
```

### Python Code Quality

Run Ruff linting:

```powershell
uv run ruff check src tests
```

Check formatting:

```powershell
uv run ruff format --check src tests
```

Format files:

```powershell
uv run ruff format src tests
```

Automated tests will be added as application logic and data pipelines are implemented.

## Continuous Integration

GitHub Actions runs automated quality and infrastructure checks on pushes and pull requests.

Current CI checks:

- Install Python dependencies using uv.
- Ruff linting.
- Ruff formatting validation.
- Terraform formatting validation.
- Terraform initialization.
- Terraform configuration validation.

Workflow configuration:

```text
.github/workflows/ci.yml
```

CI currently validates configuration and code quality. It does not deploy infrastructure or execute Databricks jobs.

## Git Workflow

The project follows a feature branch workflow:

```text
feature/* → develop → main
```

- `feature/*` — development of individual features.
- `develop` — integration branch.
- `main` — stable project version.

Example:

```powershell
git checkout -b feature/my-new-feature
git add .
git commit -m "feat: describe the change"
git push origin feature/my-new-feature
```

## Roadmap

- [x] Initialize Python project.
- [x] Configure dependency management with uv.
- [x] Configure Ruff.
- [x] Set up GitHub Actions CI.
- [x] Configure Terraform for Databricks workspace resources.
- [x] Configure Databricks Asset Bundles.
- [x] Define Unity Catalog schemas and managed volume resources.
- [ ] Design source data model.
- [ ] Generate sample hospitality datasets.
- [ ] Implement Bronze ingestion.
- [ ] Implement Silver transformations.
- [ ] Implement Gold analytical datasets.
- [ ] Add data quality checks.
- [ ] Implement unit and integration tests.
- [ ] Extend CI with automated test execution.
- [ ] Develop analytics and reporting.

## License

This project is currently under development.
