---
draft: true
description: "Setup of Databricks on AWS step by step: workspace, CloudFormation stack and platform administration cheat-sheet."
slug: setup-databricks-aws
date: 2024-05-01
categories:
  - Data Engineering
---

# Setup of Databricks on AWS

## Introduction

Databricks is a unified data analytics platform that provides a fully managed cloud-based environment for data engineering, data science, and machine learning workloads.

<!-- more -->

This article outlines the main steps to follow for setting up a Databricks architecture on AWS.

## Steps for Setting Up a Databricks Architecture

Here are the main steps to follow for setting up a Databricks architecture on AWS as part of the migration to Databricks:

1. **Evaluation of the Existing Environment**: Start by analyzing the current infrastructure, data sources, transformations, workloads, and dependencies. This will help you understand the specific requirements and plan the migration.

1. **Design of the Databricks Architecture**: Define the Databricks architecture, including the number of clusters, node configuration (instance type, number of cores, memory), storage (S3, ADLS, etc.), network connectivity, and security (IAM, virtual networks, etc.).

1. **Configuration of the AWS Environment**: Set up the necessary AWS environment, such as accounts, IAM roles, virtual networks, security groups, etc.

1. **Deployment of Databricks**: Deploy the Databricks environment on AWS, creating the workspace, clusters, libraries, etc.

1. **Data Migration**: Migrate the source data from its current location to AWS storage (S3, ADLS, etc.) using tools like AWS DataSync, Distcp, or custom scripts.

1. **Migration of Transformations**: Convert the existing transformations into Databricks notebooks or Databricks pipeline tasks. You can use automated migration tools or perform a manual conversion.

1. **Testing and Validation**: Test the migrated transformations and validate the results to ensure that the data and business logic are correctly transferred.

1. **Training and Documentation**: Train the team on the use of Databricks and document the processes, pipelines, and best practices.

1. **Production Deployment**: Once testing is successful, deploy the Databricks clusters, pipelines, and workloads into production.

1. **Monitoring and Maintenance**: Establish monitoring processes, log management, updates, and maintenance of the Databricks environment.

During the first days of the mission, you should focus on the following points:

- Understand the client's business and technical requirements
- Evaluate the existing environment
- Design a preliminary Databricks architecture
- Set up AWS accounts and required services
- Deploy a basic Databricks environment for testing

## Setup Databricks on AWS

### Sign up to Databricks (AWS cloud)

- Head over to <https://databricks.com/try-databricks> and create a new databricks account. Make sure to enter the workspace name and AWS region

![Screenshot](../../assets/setup_databricks/Lets-set-up-your-first-workspace.png){ loading=lazy }

- After clicking on the URL sent by email, you will be redirected to this databricks page :

![Screenshot](../../assets/setup_databricks/Pasted-Graphic-3.png){ loading=lazy }

- Email address of the Databricks Onboarding Desk : <onboarding-help@databricks.com>

### Create a Databricks workspace

Click on `Create a workspace` button on Databricks and chose `Quickstart (Recommended)` option

![Screenshot](../../assets/setup_databricks/image_2024-05-06-11-45-03_.png){ loading=lazy }

![Screenshot](../../assets/setup_databricks/image_2024-05-06-11-45-44_.png){ loading=lazy }

![Screenshot](../../assets/setup_databricks/image_2024-05-06-11-41-26_.png){ loading=lazy }

By clicking on `Start Quickstart`, you will be directed to AWS.

### Setup a stack on AWS

Next, we have to create a stack on AWS using a template provided by Databricks [databricks-trial.template.yaml](https://databricks-prod-public-cfts.s3.us-west-2.amazonaws.com/templates/uc-by-default-via-backend-oauth/databricks-trial.template.yaml)

![Screenshot](../../assets/setup_databricks/image_2024-05-06-11-42-34_.png){ loading=lazy }

![Screenshot](../../assets/setup_databricks/image_2024-05-06-12-40-35_.png){ loading=lazy }

### Understand the stack template

The template sets up the following (**IAM Role, S3 Bucket, Lambda Function**) resources for deploying a Databricks workspace on AWS:

- **IAM Role** (`workspaceIamRole`): This role is assumed by Databricks to manage resources within your AWS account, such as creating VPCs, subnets, security groups, and EC2 instances.
- **S3 Bucket** (`workspaceS3Bucket`): This bucket is used as the root storage location for the Databricks workspace. It stores notebook files, data, and other artifacts.
- **IAM Role** (`catalogIamRole`): This role is used by Databricks to access the S3 bucket for the Unity Catalog metastore.
- **Lambda Function** (`createCredentials`): This function interacts with the Databricks API to create credentials for the workspace, associating it with the `workspaceIamRole`.
- **Lambda Function** (`createStorageConfiguration`): This function interacts with the Databricks API to create a storage configuration for the workspace, associating it with the `workspaceS3Bucket` and the `catalogIamRole`.
- **Lambda Function** (`createWorkspace`): This function interacts with the Databricks API to create the Databricks workspace itself, using the credentials and storage configuration created by the previous Lambda functions.
- **Lambda Function** (`databricksApiFunction`): This is a helper function that the other Lambda functions use to interact with the Databricks API.
- **IAM Role** (`functionRole`): This role is assumed by the Lambda functions to perform their respective tasks.
- **S3 Bucket** (`LambdaZipsBucket`): This bucket is used to store the Lambda function code (lambda.zip) during the deployment process.

The relationships between these resources can be summarized as follows:

- The `workspaceIamRole` and `catalogIamRole` are associated with the Databricks workspace during its creation.
- The `workspaceS3Bucket` is used as the root storage location for the Databricks workspace.
- The `createCredentials`, `createStorageConfiguration`, and `createWorkspace` Lambda functions interact with the Databricks API to set up the required components (credentials, storage configuration, and workspace) for the Databricks deployment.
- The `databricksApiFunction` Lambda function is used by the other Lambda functions to interact with the Databricks API.
- The `functionRole` is assumed by the Lambda functions to perform their respective tasks.
- The `LambdaZipsBucket` is used to store the Lambda function code during the deployment process.

### Create a stack on AWS

Here is the list of parameters to enter in the `stack creation` page :

- Stack name, e.g. `databricks-workspace-stack-dev`
- Account ID (AccountId), e.g. `<databricks-account-id>`
- Session Token (SessionToken): auto generated from Databricks
- Workspace name (WorkspaceName), e.g. rd
- **IAM role** - optional

![Stack parameters](../../assets/setup_databricks/image_2024-05-06-11-51-46_.png){ loading=lazy }

Click on `Create Stack` button, multiple events will be displayed regarding our `stack creation`

![Screenshot](../../assets/setup_databricks/image_2024-05-06-11-59-06_.png){ loading=lazy }

![Screenshot](../../assets/setup_databricks/image_2024-05-06-12-00-55_.png){ loading=lazy }

### Using Databricks Workspace

![Screenshot](../../assets/setup_databricks/image_2024-05-06-18-07-12_.png){ loading=lazy }

![Screenshot](../../assets/setup_databricks/image_2024-05-06-18-10-19_.png){ loading=lazy }

![Screenshot](../../assets/setup_databricks/image_2024-05-06-18-11-08_.png){ loading=lazy }

### AWS Stack for different Databricks Workspace

The template for creating AWS Stack could be used to replicate a stack for as many workspace as required.

Possible workspace names:

- Prod for Production
- Pre Prod (pp) for Production
- Dev or Rd for Development
- Test or QA for Quality Assurance
- Staging for Staging

or by adding a reference for country, team...

- Prod-EU-DataTeam
- Dev-US-ProjectX

## Platform administration cheat-sheet

Condensed from the [Databricks administration cheat-sheet](https://docs.databricks.com/en/cheat-sheet/administration.html).

| Best practice | Impact | Docs |
|---|---|---|
| Enable Unity Catalog | **Data governance**: centralized access control, auditing, lineage and discovery across workspaces. | [Set up Unity Catalog](https://docs.databricks.com/en/data-governance/unity-catalog/get-started.html) |
| Use cluster policies | **Cost**: auto-termination, max sizes, instance restrictions. **Observability**: enforce `custom_tags`. **Security**: only allow Unity Catalog-enabled access modes. | [Cluster policies](https://docs.databricks.com/en/admin/clusters/policies.html), [Usage tags](https://docs.databricks.com/en/admin/account-settings/usage-detail-tags.html) |
| Use service principals for third-party tools | **Security**: third-party services authenticate without depending on an individual user's credentials. | [Service principals](https://docs.databricks.com/en/admin/users-groups/service-principals.html) |
| Set up SSO | **Security**: users authenticate through your identity provider. | [SSO](https://docs.databricks.com/en/security/auth-authz/index.html#sso) |
| Set up SCIM | **Security**: automatic provisioning and deprovisioning from your identity provider. | [SCIM](https://docs.databricks.com/en/admin/users-groups/scim/index.html) |
| Use account-level groups | **Data governance**: bulk access control for workspaces, resources and data. | [Groups](https://docs.databricks.com/en/admin/users-groups/groups.html), [Access control](https://docs.databricks.com/en/security/auth-authz/access-control/index.html) |
| Configure IP access lists | **Security**: block access from unsecured networks to the account console and workspaces. | [Workspace](https://docs.databricks.com/en/security/network/front-end/ip-access-list-workspace.html), [Account](https://docs.databricks.com/en/security/network/front-end/ip-access-list-account.html) |
| Customer-managed VPC with regional endpoints | **Security**: more control over networking. **Cost**: regional endpoints are cheaper than global ones. | [Customer-managed VPC](https://docs.databricks.com/en/security/network/classic/customer-managed-vpc.html) |
| Use Databricks secrets or a secrets manager | **Security**: reference secrets instead of pasting credentials in notebooks. | [Secrets](https://docs.databricks.com/en/security/secrets/index.html) |
| Expire personal access tokens | **Security**: limits the risk of long-lived or lost tokens. | [PATs](https://docs.databricks.com/en/admin/access-control/tokens.html) |
| Monitor with system tables | **Observability**: audit logs, lineage and billable usage in an analytical store. | [System tables](https://docs.databricks.com/en/admin/system-tables/index.html) |
