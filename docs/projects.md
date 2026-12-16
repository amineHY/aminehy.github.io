---
description: "Case studies in data platforms, AI/ML and cloud architecture: governed Databricks lakehouse, ingestion framework, predictive maintenance, LLM classification."
---

# Projects & case studies

Selected projects in AI/ML, Data Engineering and Cloud Architecture. Client details are kept confidential; these case studies illustrate the challenges I solve.

## Data platform engineering at ENGIE

Since 2024 I have been the architect and technical lead of an enterprise data platform at ENGIE: architecture, standards, guardrails and team enablement — designed so feature teams can ship autonomously, within clear guardrails. Internal names and figures stay confidential.

![Governed lakehouse data flow: sources, bronze, silver, gold and consumers, with governance and infrastructure as code across every layer](assets/images/data-platform-flow.svg){ .how-i-work loading=lazy }

### :material-database-cog: Governed lakehouse platform on Databricks

**Context:** ENGIE · **Challenge:** give many business teams one trusted, governed platform for their data, from raw sources to shared datamarts, and replace legacy ETL (Informatica).

=== "Solution"

    - Medallion architecture (bronze, silver, gold) on Databricks Unity Catalog, across separate development, test, pre-production and production environments
    - One gold datamart per business domain, each with an owning team
    - Event-driven orchestration: gold jobs start when their upstream tables change, instead of one large nightly job
    - Delta Sharing to expose curated data to external consumers and Power BI
    - Governance as code: ownership, tags, descriptions and grants declared in YAML and Terraform, with generated catalogs and nightly drift detection
    - Internal web apps for table lineage (bronze to shares, with impact analysis) and platform monitoring (assets, jobs, costs, access)

=== "Impact"

    - One standard path from source to consumer for every team
    - Smaller, independent jobs: faster refresh and easier incident isolation
    - Access and metadata reviewed in pull requests, not changed by hand
    - Impact of a change visible before it ships, through lineage

=== "Stack"

    Databricks · Unity Catalog · Delta Lake · Delta Sharing · Databricks Asset Bundles · Terraform · GitHub Actions · Python · React · Power BI

### :material-pipe: Config-driven ingestion framework and platform tooling

**Context:** ENGIE · **Challenge:** onboard dozens of source applications quickly, with the same quality, security and deployment rules for each.

=== "Solution"

    - Reusable Python ingestion framework: each project declares its tables in YAML, validated by Pydantic models and JSON schemas
    - Connectors for relational databases (Oracle, SQL Server, PostgreSQL, MySQL, AS400), Salesforce and Salesforce Data Cloud, and SharePoint through Microsoft Graph
    - Versioned Terraform modules for catalogs, schemas, external locations, storage credentials, jobs, grants and Delta Sharing
    - Reusable GitHub Actions pipeline: plan and deploy to pre-production on pull requests, release to production from a version tag with an approval gate
    - Config-driven CLI to provision the AWS data hub (S3, IAM), with dry run and safe re-runs
    - Migration of the project fleet from GitLab CI to GitHub Actions with a guarded, automated workflow
    - Terraform for shared compute: cluster policies, instance pools and SQL warehouses

=== "Impact"

    - New source onboarded with configuration, not new code
    - Every ingestion project built, tested and deployed the same way
    - Fixes and upgrades rolled out to the whole fleet from one place
    - Production changes only through reviewed, versioned releases

=== "Stack"

    Python · Pydantic · PySpark · Databricks · Terraform · AWS (S3, IAM) · GitHub Actions · pytest · uv

### :material-robot-outline: Agent harness for a data platform team

**Context:** ENGIE · **Challenge:** make AI coding agents useful and safe on a multi-repository data platform, for the whole team, following an AI-DLC workflow (AI-driven development lifecycle).

![Agent harness: context, capabilities, guardrails, gates and evidence around the AI coding agent](assets/images/agent-harness.svg){ .how-i-work loading=lazy }

=== "Solution"

    - **Context:** agent instructions (AGENTS.md, CLAUDE.md) generated from one source for every repository, a machine-readable repository map, persistent memory and session handoffs
    - **Capabilities:** a shared catalogue of skills and agents for Claude Code and GitHub Copilot (table onboarding, Terraform, CI, ticketing, code review, architecture diagrams), subagents chosen by cost, and MCP tools for Jira and Confluence
    - **Guardrails:** hooks that check commands and edits before and after they run, permission rules, and branch protection
    - **Gates:** lint, tests, Terraform plan and CI checks before any human review
    - **Evidence:** every task ends with a pull request, its proof and a handoff note
    - Team documentation site (MkDocs, mirrored to Confluence): onboarding, tutorials, architecture decision records and runbooks, readable by people and agents

=== "Impact"

    - Repeated tasks turned into documented, reusable skills shared across the team
    - Agents follow the same standards and guardrails as engineers
    - Supervised autonomy: agents run multi-step tasks, humans approve production changes
    - Faster onboarding for new team members

=== "Stack"

    Claude Code · GitHub Copilot CLI · Agent skills · Hooks · Subagents · MCP · MkDocs Material · Playwright

### :material-database-search: AI-ready data platform

**Context:** ENGIE · **Challenge:** let business users and AI assistants find and query the right data, with answers they can trust. Read the article (in French): [Rendre une plateforme data AI-ready](blog/posts/plateforme-data-ai-ready.md).

=== "Solution"

    - Governed metadata as code: table and column descriptions, ownership and tags in Unity Catalog, kept in the repository and reviewed in pull requests
    - A dedicated agent skill and auditor agent that write and check Unity Catalog documentation against a standard template
    - End-to-end lineage from sources to shared datasets, so an assistant can explain where data comes from
    - Genie and Agent Bricks assistants on top of the governed tables
    - Answer quality measured as the share of correct answers on a reference set of business questions, beyond documentation coverage
    - Inference costs tracked per domain

=== "Impact"

    - Data that assistants can understand without tribal knowledge
    - Same access rules for people and AI assistants, through Unity Catalog
    - Documentation kept current as part of normal delivery, not as a separate project

=== "Stack"

    Databricks · Unity Catalog · Genie · Agent Bricks · Claude Code · Terraform

## Earlier projects

### :material-lightning-bolt: Real-time energy optimization platform

**Client:** major energy company (GreenFlex – TotalEnergies) · **Challenge:** optimize energy consumption across 500+ industrial sites in real time.

=== "Solution"

    - Streaming pipeline processing 10M+ sensor readings/day
    - ML models for predictive consumption analysis
    - Anomaly detection for equipment failures
    - Real-time dashboard for operations teams

=== "Impact"

    - 25% reduction in energy costs
    - 40% faster anomaly detection
    - €2M+ annual savings

=== "Stack"

    Apache Kafka · Spark Streaming · Python · AWS (Kinesis, Lambda, S3) · TimescaleDB

### :material-train: Predictive maintenance for rail infrastructure

**Client:** SNCF Réseau · **Challenge:** predict equipment failures before they disrupt service.

=== "Solution"

    - ML pipeline on historical maintenance data
    - Ensemble models (Random Forest, XGBoost, LSTM)
    - Integration with existing CMMS systems
    - Automated alerting for maintenance teams

=== "Impact"

    - 35% reduction in unplanned maintenance
    - 15% increase in equipment uptime
    - 50+ service disruptions prevented in the first year

=== "Stack"

    Python · scikit-learn · TensorFlow · PostgreSQL · Airflow · Docker

### :material-comment-text-multiple: LLM-based document classification

**Client:** luxury goods manufacturer (TAG Heuer – LVMH) · **Challenge:** classify and route 10,000+ customer-service documents per month.

=== "Solution"

    - Fine-tuned transformers (BERT, RoBERTa) on domain data
    - Real-time classification API
    - Active-learning pipeline for continuous improvement
    - Multilingual support (FR, EN, DE, ZH)

=== "Impact"

    - 92% classification accuracy
    - 80% less manual routing time
    - Processing time from 2 days to 5 minutes

=== "Stack"

    Hugging Face Transformers · PyTorch · FastAPI · Docker · Kubernetes · MLflow

### :material-cloud-sync: Cloud data platform migration

**Client:** multiple enterprise clients · **Challenge:** migrate on-premise data infrastructure to a cloud-native architecture.

=== "Solution"

    - Cloud-native architecture (AWS/GCP)
    - ETL pipelines migrated to Spark on Databricks
    - Data lake on Delta Lake, CI/CD for data workflows
    - Client teams trained on the new platform

=== "Impact"

    - 40% infrastructure cost reduction
    - 10x faster queries
    - 60% less pipeline development time

=== "Stack"

    AWS (S3, EMR, Glue) · Databricks · Delta Lake · Terraform · GitLab CI

### :material-quadcopter: Computer vision for drone inspection

**Client:** Drone Volt Group · **Challenge:** automate infrastructure inspection from drone footage.

=== "Solution"

    - CNN models for defect detection in images and video
    - Real-time inference pipeline and web reporting interface
    - Custom-labeled dataset of 50K+ images

=== "Impact"

    - 70% faster inspections
    - 95% defect detection accuracy
    - 85% fewer human errors

=== "Stack"

    PyTorch · OpenCV · FastAPI · React · AWS SageMaker

### :material-chart-line: Time-series forecasting for industrial production

**Challenge:** forecast production volumes and resource requirements.

=== "Solution"

    - Prophet, LSTM and Transformer-based forecasting
    - Automated retraining pipeline
    - Interactive dashboard, ERP integration

=== "Impact"

    - 15% better forecast accuracy
    - Better resource allocation planning
    - €500K+ annual inventory savings

=== "Stack"

    Prophet · TensorFlow · Plotly Dash · Airflow · PostgreSQL

## Open source & personal projects

- :fontawesome-brands-medium: **[Data science blog](https://amine-hy.medium.com/)**: Spark optimization, MLOps best practices, Databricks workflow patterns, NLP with transformers. See also the [articles](blog/index.md).
- :fontawesome-brands-github: **[Teaching materials](https://github.com/aminehy/)**: Spark training (50+ consultants), data science project templates, ML pipeline examples.

## Areas of expertise

| | |
|---|---|
| **ML / AI** | Supervised/unsupervised learning, NLP, computer vision, time series, LLMs, anomaly detection |
| **Data engineering** | Spark, Kafka, Airflow, Delta Lake, data lakes, streaming, ETL/ELT |
| **Cloud & MLOps** | AWS, GCP, Azure, Databricks, MLflow, Kubernetes, CI/CD |
| **Industries** | Energy, transportation, luxury goods, finance, aerospace |

[Get in touch :material-arrow-right:](contact.md){ .md-button .md-button--primary }
