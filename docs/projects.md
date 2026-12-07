---
description: "Case studies in data platforms, AI/ML and cloud architecture: governed Databricks lakehouse, ingestion framework, predictive maintenance, LLM classification."
---

# Projects & case studies

Selected projects in AI/ML, Data Engineering and Cloud Architecture. Client details are kept confidential; these case studies illustrate the challenges I solve.

## Data platform engineering at ENGIE

Since 2024 I have been the technical lead of an enterprise data platform at ENGIE: architecture, standards, delivery tooling and team enablement. Internal names and figures stay confidential.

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

### :material-robot-outline: AI-assisted engineering at team scale

**Context:** ENGIE · **Challenge:** make AI coding agents useful and safe on a multi-repository data platform, for the whole team.

=== "Solution"

    - Shared catalogue of skills and agents for GitHub Copilot and Claude Code: table onboarding, Terraform, CI, ticketing, code review, architecture diagrams
    - Workspace hub with agent instructions generated from one source, a repository map and session handoffs
    - Guardrail hooks that block risky commands and check edits automatically
    - Team documentation site (MkDocs, mirrored to Confluence): onboarding, tutorials, architecture decision records, runbooks, with browser tests

=== "Impact"

    - Repeated tasks turned into documented, reusable skills
    - Agents follow the same standards and guardrails as engineers
    - Faster onboarding for new team members

=== "Stack"

    GitHub Copilot CLI · Claude Code · MCP · MkDocs Material · Playwright · draw.io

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

[Work with me :material-arrow-right:](contact.md){ .md-button .md-button--primary }
