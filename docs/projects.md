---
description: "Case studies in AI/ML, data engineering and cloud architecture: real-time energy optimization, predictive maintenance, LLM document classification."
---

# Projects & case studies

Selected projects in AI/ML, Data Engineering and Cloud Architecture. Client details are kept confidential; these case studies illustrate the challenges I solve.

## Professional projects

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
