---
id: cl-05-iac
title: "Infrastructure as Code"
domain: cloud-computing
subdomain: devops
description: "Infrastructure as Code (IaC): defining and managing infrastructure through code. Covers declarative vs imperative approaches, major tools (Terraform, Pulumi, CloudFormation, Ansible, Chef, Puppet), state management, modules, CI/CD integration, drift detection, and best practices for reproducible infrastructure."
abstract: "This treatise examines Infrastructure as Code—the practice of defining infrastructure through version-controlled code. It contrasts declarative (Terraform, CloudFormation) and imperative (Ansible, Chef, Puppet) approaches; develops Terraform in detail (HCL syntax, providers, resources, state, modules, workspaces, remote state); covers Pulumi (multi-language IaC); and discusses Ansible for configuration management. It addresses state management (local vs remote, locking, secrets), drift detection, CI/CD integration, testing (terraform plan, policy as code with Sentinel/OPA), and best practices: modular design, environment promotion, secrets management, and documentation."
keywords: [Infrastructure as Code, Terraform, Pulumi, CloudFormation, Ansible, state management, DevOps, GitOps]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Terraform documentation; HashiCorp Learn"
  - "Pulumi documentation; AWS CloudFormation documentation"
  - "Ansible documentation; Red Hat Ansible"
evidence_class: widely_accepted_practice
related: [cl-04-kubernetes, cl-07-security, cl-12-economics]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/23_CLOUD_COMPUTING/05_iac.md
document_type: document
last_reviewed: 2026-11-25
---

# Infrastructure as Code



## 1. Why IaC

Manually provisioning infrastructure (clicking in console, running scripts) is error-prone, slow, and unrepeatable. **Infrastructure as Code** treats infrastructure like application code: version-controlled, reviewable, testable, reproducible.

Benefits:
- **Reproducibility**: same code → same infrastructure.
- **Version control**: track changes, rollback, audit.
- **Collaboration**: code review for infrastructure changes.
- **Automation**: CI/CD pipelines deploy infrastructure.
- **Documentation**: code is self-documenting.
- **Disaster recovery**: rebuild infrastructure from code.

## 2. Declarative vs Imperative

### 2.1 Declarative (Desired State)

Describe **what** you want; tool figures out **how** to achieve it.

```hcl
# Terraform (declarative)
resource "aws_instance" "web" {
  ami           = "ami-12345"
  instance_type = "t3.micro"
}
```

Pros: idempotent, self-healing, easier to reason about.
Cons: less control, potential surprises in how tool achieves state.

### 2.2 Imperative (Procedural)

Specify **how** to achieve state; step-by-step commands.

```yaml
# Ansible (imperative-ish)
- name: Install nginx
  apt:
    name: nginx
    state: present
```

Pros: fine-grained control, familiar programming model.
Cons: not idempotent by default, harder to reason about final state.

Most modern IaC is declarative; Ansible/Chef/Puppet are configuration management (imperative-ish) often used alongside.

## 3. Terraform

Terraform (HashiCorp) is the dominant IaC tool: declarative, multi-cloud, state-based.

### 3.1 Core Concepts

- **Provider**: plugin for cloud/API (aws, azurerm, google, kubernetes, docker).
- **Resource**: infrastructure object (aws_instance, aws_s3_bucket, kubernetes_deployment).
- **Data source**: read existing infrastructure.
- **Variable**: input parameters.
- **Output**: exported values.
- **Module**: reusable component.
- **State**: mapping of resources to real-world objects.

### 3.2 HCL Example

```hcl
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

variable "aws_region" {
  default = "us-east-1"
}

resource "aws_vpc" "main" {
  cidr_block = "10.0.0.0/16"
  tags = { Name = "main-vpc" }
}

resource "aws_subnet" "public" {
  vpc_id            = aws_vpc.main.id
  cidr_block        = "10.0.1.0/24"
  availability_zone = "us-east-1a"
  map_public_ip_on_launch = true
}

resource "aws_instance" "web" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t3.micro"
  subnet_id     = aws_subnet.public.id
  tags = { Name = "web-server" }
}

output "instance_ip" {
  value = aws_instance.web.public_ip
}
```

### 3.3 Workflow

```bash
terraform init      # initialize providers, backend
terraform plan      # preview changes
terraform apply     # apply changes
terraform destroy   # destroy infrastructure
```

### 3.4 State Management

State maps Terraform resources to real infrastructure. Critical for:
- Tracking what exists.
- Dependency resolution.
- Preventing duplicate resources.

**Remote state**: store in S3 + DynamoDB (AWS), Azure Blob, GCS, Terraform Cloud, or HCP Terraform. Enables team collaboration, locking, state versioning.

```hcl
terraform {
  backend "s3" {
    bucket         = "my-terraform-state"
    key            = "prod/terraform.tfstate"
    region         = "us-east-1"
    dynamodb_table = "terraform-locks"
    encrypt        = true
  }
}
```

### 3.5 Modules

Reusable components:

```hcl
module "vpc" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "~> 5.0"
  name    = "main"
  cidr    = "10.0.0.0/16"
  azs     = ["us-east-1a", "us-east-1b"]
  public_subnets  = ["10.0.1.0/24", "10.0.2.0/24"]
  private_subnets = ["10.0.3.0/24", "10.0.4.0/24"]
}
```

### 3.6 Workspaces

Separate state for environments (dev/staging/prod):

```bash
terraform workspace new dev
terraform workspace select prod
```

Or use separate state files per environment (recommended for isolation).

## 4. Pulumi

Pulumi allows IaC in general-purpose languages (TypeScript, Python, Go, C#) instead of HCL.

```typescript
import * as aws from "@pulumi/aws";

const vpc = new aws.ec2.Vpc("main", { cidrBlock: "10.0.0.0/16" });
const subnet = new aws.ec2.Subnet("public", {
  vpcId: vpc.id,
  cidrBlock: "10.0.1.0/24",
});
const instance = new aws.ec2.Instance("web", {
  ami: "ami-0c55b159cbfafe1f0",
  instanceType: "t3.micro",
  subnetId: subnet.id,
});
```

Pros: familiar languages, IDE support, testing frameworks.
Cons: less mature ecosystem than Terraform; state management similar.

## 5. CloudFormation

AWS-native declarative IaC; templates in JSON/YAML; integrates with AWS services.

```yaml
Resources:
  VPC:
    Type: AWS::EC2::VPC
    Properties:
      CidrBlock: 10.0.0.0/16
  Subnet:
    Type: AWS::EC2::Subnet
    Properties:
      VpcId: !Ref VPC
      CidrBlock: 10.0.1.0/24
```

Pros: AWS-native, tight integration, StackSets for multi-account.
Cons: AWS-only, verbose JSON/YAML, slower development.

## 6. Configuration Management

IaC provisions infrastructure; configuration management configures it.

### 6.1 Ansible

Agentless; YAML playbooks; SSH-based.

```yaml
- hosts: webservers
  become: yes
  tasks:
    - name: Install nginx
      apt:
        name: nginx
        state: present
    - name: Start nginx
      service:
        name: nginx
        state: started
        enabled: yes
```

### 6.2 Chef/Puppet

Agent-based; Ruby DSL; more complex; enterprise features.

## 7. CI/CD Integration

IaC fits into CI/CD pipelines:

```yaml
# GitHub Actions example
name: Deploy Infrastructure
on: [push]
jobs:
  terraform:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: hashicorp/setup-terraform@v2
      - run: terraform init
      - run: terraform plan -out=tfplan
      - run: terraform apply tfplan
```

Best practices:
- **Plan in PR**: run `terraform plan` on pull requests; review changes.
- **Apply on merge**: automated apply after approval.
- **Environment promotion**: dev → staging → prod with increasing gates.
- **Policy as code**: Sentinel (Terraform), OPA (Open Policy Agent), Checkov for compliance.

## 8. Drift Detection

Infrastructure drifts when manual changes are made outside IaC. Detection:
- `terraform plan` shows drift (desired vs actual).
- `terraform refresh` updates state from real infrastructure.
- Periodic `terraform plan` in CI to detect drift.

Remediation: `terraform apply` to reconcile; or `terraform import` to adopt manual changes.

## 9. Best Practices

- **Modular design**: reuse modules; keep modules focused.
- **Environment separation**: separate state per environment; promote changes.
- **Remote state**: team collaboration, locking, versioning.
- **Secrets management**: never commit secrets; use vault, cloud secret managers, or environment variables.
- **Testing**: `terraform validate`, `terraform plan` review, policy as code.
- **Documentation**: README for modules; comments in code.
- **Tagging**: consistent tags for cost allocation, ownership.

## 10. Summary

Infrastructure as Code transforms infrastructure management from manual, error-prone processes to version-controlled, automated, reproducible workflows. Terraform dominates with its declarative HCL and multi-cloud support; Pulumi offers general-purpose languages; CloudFormation is AWS-native. Configuration management (Ansible, Chef, Puppet) complements IaC. Best practices: modular design, remote state, CI/CD integration, drift detection, and secrets management. IaC is essential for modern DevOps and cloud-native architectures.

## 11. Terraform in Depth

Terraform is the dominant IaC tool. Its core concepts:

### HCL (HashiCorp Configuration Language)

HCL is Terraform's declarative language. It describes *what* infrastructure should exist, not *how* to create it. Terraform's engine computes the difference between current state and desired state, then applies changes.

```hcl
terraform {
  required_version = ">= 1.5"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  backend "s3" {
    bucket         = "my-terraform-state"
    key            = "prod/terraform.tfstate"
    region         = "us-east-1"
    dynamodb_table = "terraform-locks"
    encrypt        = true
  }
}

provider "aws" {
  region = "us-east-1"
  default_tags {
    tags = {
      Environment = "production"
      ManagedBy   = "terraform"
      Team        = "platform"
    }
  }
}

resource "aws_vpc" "main" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = {
    Name = "main-vpc"
  }
}

resource "aws_subnet" "public" {
  count             = 2
  vpc_id            = aws_vpc.main.id
  cidr_block        = cidrsubnet(aws_vpc.main.cidr_block, 8, count.index)
  availability_zone = data.aws_availability_zones.available.names[count.index]

  map_public_ip_on_launch = true
  tags = {
    Name = "public-subnet-${count.index}"
  }
}

data "aws_availability_zones" "available" {
  state = "available"
}
```

Key concepts:
- **Resources**: cloud objects (VPC, subnet, EC2 instance). Defined with `resource "type" "name" {}`.
- **Data sources**: read-only lookups of existing infrastructure (`data "aws_ami" "ubuntu" {}`).
- **Variables**: parametered inputs (`variable "instance_type" { default = "t3.micro" }`).
- **Outputs**: exported values for other configurations or CI/CD (`output "vpc_id" { value = aws_vpc.main.id }`).
- **Locals**: computed values within a configuration (`locals { common_tags = { ... } }`).
- **Modules**: reusable packages of Terraform code (`module "vpc" { source = "./modules/vpc" ... }`).

### State Management

Terraform state (`terraform.tfstate`) is a JSON file that maps resources in configuration to real-world objects. It tracks resource IDs, attributes, and dependencies. State is critical: Terraform uses it to determine what to create, update, or destroy.

Best practices:
- **Remote state**: Store state in S3, Azure Blob, GCS, or Terraform Cloud. Never commit state to Git (it contains sensitive data).
- **State locking**: Use DynamoDB (AWS), Blob leases (Azure), or Terraform Cloud locking to prevent concurrent modifications.
- **State isolation**: Use separate state files for environments (dev, staging, prod) or for logical components. Terraform workspaces or separate directories achieve this.
- **State encryption**: Enable encryption at rest for state storage.

### Modules and Composition

Modules are Terraform's mechanism for reuse. A module is a directory containing `.tf` files. You can use community modules (Terraform Registry) or write your own. Best practices:
- Keep modules small and focused (single responsibility).
- Version modules using Git tags or Terraform Registry versioning.
- Pass variables explicitly; avoid hardcoding values.
- Use outputs to expose values needed by other modules.

### Terraform Workflow

```bash
terraform init        # initialize backend and download providers/modules
terraform plan        # preview changes (creates plan file)
terraform apply       # apply changes (optionally use plan file)
terraform destroy     # destroy all resources in state
terraform import      # import existing resources into state
terraform state       # inspect/modify state
terraform fmt         # format configuration files
terraform validate    # validate configuration syntax
```

The `plan` → `review` → `apply` workflow is central to safe IaC. Always review plans before applying, especially in production. Use `terraform plan -out=plan.tfplan` to create a saved plan and `terraform apply plan.tfplan` to apply exactly that plan.

## 12. Pulumi: IaC in General-Purpose Languages

Pulumi is an alternative to Terraform that allows writing infrastructure in general-purpose languages (TypeScript, Python, Go, C#) instead of HCL. This provides:
- **Full language features**: loops, conditionals, functions, classes, type checking.
- **Existing libraries**: use npm/pip packages for utilities.
- **Better testing**: unit test infrastructure code with standard testing frameworks.
- **IDE support**: autocomplete, refactoring, debugging.

```typescript
import * as aws from "@pulumi/aws";

const vpc = new aws.ec2.Vpc("main", {
  cidrBlock: "10.0.0.0/16",
  enableDnsHostnames: true,
  enableDnsSupport: true,
});

const publicSubnet = new aws.ec2.Subnet("public", {
  vpcId: vpc.id,
  cidrBlock: "10.0.1.0/24",
  availabilityZone: "us-east-1a",
  mapPublicIpOnLaunch: true,
});

export const vpcId = vpc.id;
```

Pulumi also supports Terraform providers, so you can reuse existing provider ecosystems. Pulumi's state model is similar to Terraform's (per-stack state files).

When to choose Pulumi over Terraform:
- Team prefers general-purpose languages over HCL.
- Need advanced programming constructs (complex logic, data transformations).
- Want to unit test infrastructure code.
- Already invested in TypeScript/Python/Go ecosystems.

## 13. CloudFormation and AWS CDK

**AWS CloudFormation** is AWS-native IaC. It uses JSON or YAML templates to define AWS resources. CloudFormation is deeply integrated with AWS services and supports AWS-specific features (custom resources, macros, drift detection). However, it is AWS-only and has a steeper learning curve for multi-cloud scenarios.

**AWS CDK** (Cloud Development Kit) is a higher-level abstraction that lets you define CloudFormation stacks using TypeScript, Python, Java, or C#. CDK generates CloudFormation templates from your code, providing constructs (L1, L2, L3) for different abstraction levels. CDK is AWS-only but provides a more productive development experience than raw CloudFormation.

**Azure Resource Manager (ARM) templates** and **Azure Bicep** serve similar roles for Azure. **Google Cloud Deployment Manager** and **Terraform** serve GCP.

## 14. Configuration Management: Ansible, Chef, Puppet

IaC manages *infrastructure* (VMs, networks, databases). Configuration management manages *software* on existing infrastructure (installing packages, configuring services, deploying applications). The distinction is blurring with modern tools, but the traditional separation remains useful.

**Ansible** is agentless, uses YAML playbooks, and is push-based. It connects to hosts via SSH/WinRM and executes tasks. Ansible is simple, idempotent, and has a large module ecosystem.

```yaml
---
- name: Configure web servers
  hosts: webservers
  become: yes
  tasks:
    - name: Install Nginx
      apt:
        name: nginx
        state: present
        update_cache: yes

    - name: Start Nginx
      service:
        name: nginx
        state: started
        enabled: yes

    - name: Deploy application
      copy:
        src: ./app
        dest: /var/www/html
        owner: www-data
        group: www-data
        mode: '0644'
```

**Chef** uses Ruby DSL and a client-server or local mode. **Puppet** uses Puppet DSL and a master-agent model. Both are more complex than Ansible but offer stronger configuration drift detection and reporting.

Modern trend: configuration management is being replaced by immutable infrastructure (containers, serverless) and GitOps (Kubernetes). Ansible remains useful for provisioning, bootstrapping, and managing non-containerized systems.

## 15. State Management Challenges and Solutions

State management is the hardest part of IaC. Common challenges:

### State Drift

Drift occurs when actual infrastructure differs from state. Causes: manual changes, console modifications, failed applies, or external automation. Detection: `terraform plan` shows drift; `terraform refresh` updates state. Prevention: restrict console access, use policy as code (OPA, Sentinel), and implement change management.

### State Conflicts

Concurrent applies to the same state cause conflicts. Solutions: state locking (DynamoDB, Blob leases, Terraform Cloud), CI/CD pipelines with serialized applies, and separate state files per environment.

### State Secrets

State files contain sensitive data (passwords, private keys, connection strings). Solutions: encrypt state at rest, use external secret stores (Vault, AWS Secrets Manager) for sensitive values, and avoid storing secrets in state by using data sources or ephemeral resources.

### State Migration

Moving state between backends or restructuring configurations requires `terraform state mv` or `terraform state rm` + `import`. Plan carefully; test in non-production first.

## 16. Policy as Code and Compliance

Policy as code enforces organizational rules on infrastructure. Tools:

- **Open Policy Agent (OPA)**: General-purpose policy engine. Rego language for policy definition. Integrates with Terraform (via Conftest), Kubernetes (via Gatekeeper), and CI/CD.
- **Sentinel**: HashiCorp's policy framework for Terraform Cloud/Enterprise.
- **Checkov**: Static analysis for IaC files (Terraform, CloudFormation, Kubernetes, Dockerfile). Detects security misconfigurations.
- **tfsec**: Terraform security scanner.
- **Conftest**: Policy testing for structured data (HCL, JSON, YAML).

Example OPA policy (Rego):

```rego
package terraform.require_tags

deny[msg] {
  resource := input.resource.aws_instance.example
  not resource.tags.Environment
  msg := "EC2 instance must have Environment tag"
}
```

Policy as code ensures compliance with security baselines, tagging requirements, and cost controls before infrastructure is deployed.

## 17. CI/CD Integration

IaC integrates with CI/CD pipelines for automated infrastructure deployment:

```yaml
# GitHub Actions example
name: Terraform CI/CD
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
jobs:
  plan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: hashicorp/setup-terraform@v2
      - run: terraform init
      - run: terraform plan -out=tfplan
      - uses: actions/upload-artifact@v3
        with:
          name: tfplan
          path: tfplan
  apply:
    needs: plan
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    environment: production
    steps:
      - uses: actions/checkout@v3
      - uses: hashicorp/setup-terraform@v2
      - run: terraform init
      - uses: actions/download-artifact@v3
        with:
          name: tfplan
      - run: terraform apply tfplan
```

Best practices:
- Run `terraform plan` on every PR; review plans in PR comments.
- Require approval for production applies (GitHub environments, GitLab protected branches).
- Use separate state files or workspaces per environment.
- Implement drift detection schedules (nightly `terraform plan` to detect drift).
- Integrate policy as code checks in CI.

## 18. Best Practices Summary

1. **Version control everything**: all IaC code in Git, with code review.
2. **Remote state with locking**: never use local state for team projects.
3. **Modular design**: small, reusable modules; compose them for environments.
4. **Environment promotion**: dev → staging → prod with increasing controls.
5. **Secrets management**: never store secrets in code or state; use external secret stores.
6. **Policy as code**: enforce security and compliance rules automatically.
7. **CI/CD integration**: automated plan/apply with approval gates.
8. **Drift detection**: regular `terraform plan` to detect and remediate drift.
9. **Documentation**: README files, module documentation, architecture diagrams.
10. **Tagging**: consistent tags for cost allocation, ownership, and automation.

## 19. Exercises

1. **Terraform module design**: Design a Terraform module for a VPC with public/private subnets, NAT gateway, and security groups. Specify inputs, outputs, and resources. Consider multi-AZ deployment.
2. **State migration**: You have a Terraform configuration with local state and want to migrate to S3 backend with DynamoDB locking. Write the migration steps and explain potential pitfalls.
3. **Policy implementation**: Write an OPA policy that denies EC2 instances without encryption, without proper tags, or with public IPs in private subnets. Test it against sample Terraform plans.
4. **CI/CD pipeline**: Design a GitHub Actions workflow for Terraform that runs plan on PRs, requires approval for prod applies, and detects drift nightly. Specify triggers, jobs, and secrets management.
5. **Tool comparison**: Compare Terraform, Pulumi, and CloudFormation for a multi-cloud scenario (AWS + Azure + GCP). Consider: language choice, provider support, state management, learning curve, and ecosystem. Recommend one for a team of 10 engineers.

## 20. IaC Anti-Patterns

Common anti-patterns to avoid:

- **ClickOps**: Making manual changes in the cloud console instead of IaC. Leads to drift, undocumented infrastructure, and irreproducible environments.
- **Monolithic configurations**: One giant Terraform configuration for everything. Hard to review, test, and maintain. Use modules and separate state files.
- **State in Git**: Committing `terraform.tfstate` to version control. Exposes secrets and causes conflicts. Use remote backends.
- **No plan review**: Applying changes without reviewing `terraform plan`. Use CI/CD with plan artifacts and approval gates.
- **Hardcoded values**: Embedding environment-specific values in modules. Use variables, locals, and tfvars files.
- **Ignoring drift**: Not detecting or remediating drift. Implement regular `terraform plan` checks.
- **No testing**: Not validating configurations before apply. Use `terraform validate`, `terraform plan`, policy as code, and testing frameworks.

## 21. IaC Maturity Model

Organizations progress through IaC maturity levels:

1. **Manual**: Infrastructure created manually via console/CLI.
2. **Scripted**: Shell scripts or basic automation for provisioning.
3. **IaC**: Declarative IaC tools (Terraform, CloudFormation) for infrastructure.
4. **GitOps**: Infrastructure changes via Git commits; automated reconciliation (ArgoCD, Flux).
5. **Policy-driven**: Policy as code enforced automatically; compliance as code.

Higher maturity correlates with better reproducibility, auditability, and operational efficiency.

## 22. Further Reading

- "Terraform: Up & Running" by Yevgeniy Brikman — comprehensive Terraform guide.
- Terraform documentation (developer.hashicorp.com/terraform) — authoritative reference.
- "Infrastructure as Code" by Kief Morris — principles and practices.
- Pulumi documentation (pulumi.com) — Pulumi guide.
- Open Policy Agent documentation (openpolicyagent.org) — policy as code.
