# AWS Pricing Calculator — Service Entry Frequency Guide

This document lists all 159 services in the AWS Pricing Calculator and indicates whether an AI agent
should add them **once** (aggregate all usage in a single entry) or **multiple times** (one entry per
distinct configuration variant).

**Rule of thumb:** A service needs multiple entries when different configurations carry a different
per-unit price — i.e., the rate itself changes depending on instance type, model, tier, or edition,
not just the quantity consumed.

---

## Multiple-Entry Services

These services must be added once **per distinct configuration variant**. Adding everything into a
single entry will produce an incorrect estimate because the per-unit pricing differs by configuration.

| Service | Add once per… | Example |
|---------|---------------|---------|
| Amazon Bedrock | Model selected | Add separately for each model: Claude 4.5 Haiku, Claude 4.6 Sonnet, Llama 3, Titan, etc. |
| Amazon EC2 | Instance type + OS + pricing model combination | Separate entries for t4g.medium (Linux, On-Demand) and m6i.xlarge (Linux, Reserved 1yr) |
| Windows Server and SQL Server on Amazon EC2 | Instance type + OS/SQL edition combination | Separate entries for each instance type × edition pairing |
| Amazon Elastic Block Store (EBS) | Volume type | Separate entries for gp3, io2, st1, sc1 volumes — each has different per-GB/IOPS pricing |
| Amazon EKS | Node group (instance type) | Separate entry per node group using a different instance type |
| AWS Fargate | Task definition (vCPU + memory allocation) | Separate entries for 0.25 vCPU/0.5 GB and 4 vCPU/8 GB task sizes |
| Amazon SageMaker | Use type × instance type | Separate entries for training (ml.p3.2xlarge), inference endpoint (ml.g4dn.xlarge), and processing jobs (ml.m5.xlarge) |
| Amazon WorkSpaces | Bundle type | Separate entries for each bundle: Value, Standard, Performance, Power, Graphics, GraphicsPro |
| Amazon Lightsail | Plan/bundle | Separate entries for each Lightsail plan (nano, micro, small, medium, large, etc.) |
| Amazon Aurora MySQL-Compatible | Instance type | Separate entries for db.r6g.large and db.r6g.4xlarge writer/reader nodes |
| Amazon Aurora PostgreSQL-Compatible DB | Instance type | Same as Aurora MySQL — one entry per instance type |
| Amazon RDS for MySQL | Instance class | Separate entries for db.t3.micro and db.r6g.xlarge |
| Amazon RDS for PostgreSQL | Instance class | Separate entries per instance class |
| Amazon RDS for Oracle | Instance class + license model | Separate entries per class/license combination |
| Amazon RDS for SQL Server | Instance class + edition | Separate entries for SQL Server Standard vs Enterprise on different instance classes |
| Amazon RDS for MariaDB | Instance class | Separate entries per instance class |
| Amazon RDS for Db2 | Instance class | Separate entries per instance class |
| Amazon RDS Custom for Oracle | Instance class | Separate entries per instance class |
| Amazon RDS Custom for SQL Server | Instance class | Separate entries per instance class |
| Amazon RDS on AWS Outposts | Instance class | Separate entries per instance class |
| Amazon DocumentDB (with MongoDB compatibility) | Instance type | Separate entries per instance class |
| Amazon Neptune | Instance type | Separate entries per instance class |
| Amazon ElastiCache | Node type | Separate entries for cache.r6g.large and cache.r6g.4xlarge |
| Amazon MemoryDB | Node type | Separate entries per node type |
| Amazon OpenSearch Service | Node role + instance type | Separate entries for data nodes (r6g.large), dedicated master nodes (m6g.large), and UltraWarm nodes (ultrawarm1.medium) |
| Amazon Redshift | Node type | Separate entries for RA3 and DC2 node types — each has different per-node pricing |
| Amazon Managed Streaming for Apache Kafka (MSK) | Broker instance type | Separate entries per broker instance type |
| Amazon MQ | Broker instance type + engine | Separate entries for ActiveMQ and RabbitMQ brokers, and per broker instance size |
| Elastic Load Balancing | Load balancer type | Separate entries for Application Load Balancer (ALB), Network Load Balancer (NLB), and Gateway Load Balancer — each has different LCU pricing |
| Amazon FSx for Lustre | File system configuration | Separate entries per deployment type (Scratch 1, Scratch 2, Persistent) or storage capacity tier |
| Amazon FSx for NetApp ONTAP | Configuration | Separate entries per deployment type or storage tier |
| Amazon FSx for OpenZFS | Configuration | Separate entries per deployment type or throughput capacity |
| Amazon FSx for Windows File Server | Configuration | Separate entries per deployment type or storage type |
| AWS Direct Connect | Port speed | Separate entries for 1 Gbps, 10 Gbps, and 100 Gbps ports — each has different hourly port pricing |
| AWS Storage Gateway | Gateway type | Separate entries for S3 File Gateway, FSx File Gateway, Volume Gateway, and Tape Gateway |
| AWS Elemental MediaLive | Channel type / resolution | Separate entries per channel input type and output resolution (SD, HD, UHD) |
| AWS Elemental MediaConnect | Flow type | Separate entries per flow configuration if different pricing tiers apply |
| AWS Transfer Family | Protocol endpoint type | Separate entries for SFTP, FTPS, FTP, and AS2 — each endpoint type is priced separately |
| Amazon EMR | Cluster configuration | Separate entries per cluster or per node type (master, core, task) if using different instance types |
| AWS CodeBuild | Compute type | Separate entries for Linux small, medium, large, and GPU compute types — each has a different per-build-minute rate |
| AWS Database Migration Service | Replication instance class | Separate entries per replication instance type |
| Amazon Kinesis Data Streams | Stream mode | Separate entries if using both Provisioned (priced per shard) and On-Demand (priced per GB) modes |
| Amazon Managed Service for Apache Flink | Application configuration | Separate entries per application if using different KPU counts or parallelism settings |
| AWS PCS | Compute node instance type | Separate entries per instance type used for compute nodes |
| Amazon GameLift Servers | Fleet configuration | Separate entries per fleet using different instance types |
| AWS Lambda | Memory configuration | Separate entries per distinct memory allocation (128 MB, 1024 MB, 3008 MB, etc.) — the per-GB-second rate is the same, but grouping by memory makes estimates traceable; required when duration pricing differs by architecture (x86 vs ARM) |
| Amazon QuickSight | User type | Separate entries for Authors (higher per-user rate) and Readers (lower per-user or session rate) |
| Amazon Kendra | Edition | Separate entries for Developer Edition and Enterprise Edition — fixed monthly costs differ significantly |
| Amazon Simple Storage Service (S3) | Storage class | Separate entries for Standard, Intelligent-Tiering, Standard-IA, One Zone-IA, Glacier Instant Retrieval, Glacier Flexible Retrieval, and Glacier Deep Archive — per-GB rates differ by class |
| Amazon CloudHSM | Cluster | Separate entries per HSM cluster if using multiple clusters |
| Amazon Elastic VMware Service | Configuration | Separate entries per host configuration if different instance families are used |
| Amazon Elastic Graphics | Accelerator type | Separate entries per graphics accelerator type attached to EC2 instances |
| Amazon SageMaker Ground Truth | Labeling task type | Separate entries per task type (image, text, video) as unit pricing differs |

---

## Single-Entry Services

These services are added **once** per estimate. All usage (volumes, requests, data transfer, etc.) is
aggregated into that single entry regardless of internal variation. The calculator captures pricing
differences through sub-fields within the entry rather than requiring multiple entries.

| Service | Notes |
|---------|-------|
| Amazon API Gateway | Aggregate all HTTP, REST, and WebSocket usage into one entry |
| Amazon AppFlow | Aggregate all flow runs |
| Amazon Athena | Aggregate all query data scanned |
| Amazon Augmented AI | Aggregate all reviewed objects across Rekognition, Textract, and custom models |
| Amazon Bedrock AgentCore | One entry per agent deployment configuration |
| Amazon CloudFront | One entry aggregating all distribution traffic; add a second entry only if a second distribution has materially different pricing behavior |
| Amazon CloudWatch | Aggregate all metrics, logs, alarms, dashboards, and Contributor Insights |
| Amazon CodeGuru Reviewer | Aggregate all lines of code reviewed |
| Amazon Cognito | Aggregate all monthly active users; the entry has sub-fields for free tier and paid tiers |
| Amazon Comprehend | Aggregate all NLP API calls across analysis types |
| Amazon Comprehend Medical | Aggregate all medical NLP API calls |
| Amazon Data Firehose | Aggregate all data ingested across delivery streams |
| Amazon Detective | Aggregate all data ingested |
| Amazon DynamoDB | Aggregate all read/write capacity or on-demand request units across tables |
| Amazon EventBridge | Aggregate all events published |
| Amazon File Cache | One entry per cache deployment |
| Amazon FinSpace Dataset Browser | One entry per workspace |
| Amazon Forecast | Aggregate all forecast units generated |
| Amazon Fraud Detector | Aggregate all predictions made |
| Amazon GuardDuty | Aggregate all analyzed data volumes |
| Amazon Healthlake | Aggregate all data stored and queries |
| Amazon Inspector | Aggregate all resources scanned |
| Amazon Keyspaces | Aggregate all read/write request units and storage |
| Amazon Kinesis Video Streams | Aggregate all video data ingested and consumed |
| Amazon Location Service | Aggregate all API calls across maps, places, routing, and tracking |
| Amazon Lookout for Metrics | Aggregate all anomaly detector configurations |
| Amazon Lookout for Vision | Aggregate all images analyzed |
| Amazon Macie | Aggregate all S3 buckets evaluated and objects classified |
| Amazon Managed Grafana | One entry per workspace (pricing is per active editor/viewer seat) |
| Amazon Managed Service for Prometheus | Aggregate all metrics ingested and queried |
| Amazon Managed Workflows for Apache Airflow (MWAA) | One entry per MWAA environment size |
| Amazon Neptune | See Multiple-Entry Services — per instance type |
| Amazon OpenSearch Service | See Multiple-Entry Services — per node role/type |
| Amazon Personalize | Aggregate all training and inference activity |
| Amazon Pinpoint | Aggregate all messages sent across all channels |
| Amazon Polly | Aggregate all characters synthesized |
| Amazon Quantum Ledger Database (QLDB) | Aggregate all I/O requests and storage |
| Amazon Rekognition | Aggregate all API calls across all detection features |
| Amazon Route 53 | Aggregate all hosted zones, queries, health checks, and resolver endpoints |
| Amazon Security Lake | Aggregate all data ingested and queried |
| Amazon Simple Email Service (SES) | Aggregate all emails sent and received |
| Amazon Simple Notification Service (SNS) | Aggregate all notifications across all protocols |
| Amazon Simple Queue Service (SQS) | Aggregate all requests; the entry has sub-fields for Standard and FIFO queues |
| Amazon Simple Workflow Service (SWF) | Aggregate all workflow executions and activity tasks |
| Amazon Textract | Aggregate all pages processed across all feature types |
| Amazon Timestream | Aggregate all writes and queries |
| Amazon Transcribe | Aggregate all minutes transcribed |
| Amazon Transcribe Medical | Aggregate all minutes transcribed |
| Amazon Translate | Aggregate all characters translated |
| Amazon Verified Permissions | Aggregate all authorization requests |
| Amazon Virtual Private Cloud (VPC) | Aggregate all NAT Gateway data, VPC endpoints, and flow logs |
| Amazon WorkSpaces Applications | One entry aggregating all AppStream-backed application usage |
| AWS Amplify | Aggregate all build minutes, storage, and data transfer |
| AWS App Runner | One entry per service configuration; add multiple entries if services use different vCPU/memory combos (see Multiple-Entry Services) |
| AWS Application Migration Service | Aggregate all servers being migrated |
| AWS AppSync | Aggregate all query and mutation units |
| AWS Audit Manager | Aggregate all active assessments |
| AWS B2B Data Interchange | Aggregate all processed transactions |
| AWS Backup | Aggregate all backup storage across all services |
| AWS Certificate Manager | Aggregate all certificates provisioned |
| AWS Cloud Map | Aggregate all namespaces and health check queries |
| AWS CloudFormation | Aggregate all handler operations |
| AWS CloudHSM | See Multiple-Entry Services if using multiple clusters |
| AWS CloudTrail | Aggregate all events recorded |
| AWS CodeArtifact | Aggregate all storage and requests |
| AWS CodeDeploy | Aggregate all deployment instances |
| AWS CodePipeline | Aggregate all active pipelines |
| AWS Config | Aggregate all configuration items recorded and rules evaluated |
| AWS Data Transfer | One entry aggregating all cross-region and internet-bound data transfer |
| AWS DataSync | Aggregate all data transferred |
| AWS Deadline Cloud | Aggregate all render usage |
| AWS Directory Service | One entry per directory type (Simple AD, Managed Microsoft AD) |
| AWS Elastic Disaster Recovery | Aggregate all protected servers |
| AWS Elemental Media Tailor | Aggregate all ad-insertion requests |
| AWS Elemental MediaConvert | Aggregate all output minutes by tier |
| AWS Elemental MediaPackage | Aggregate all packaged content |
| AWS Entity Resolution | Aggregate all records matched |
| AWS Fault Injection Service (FIS) | Aggregate all experiment hours |
| AWS Firewall Manager | Aggregate all policies and accounts protected |
| AWS Glue | Aggregate all DPU-hours across ETL jobs, crawlers, and DataBrew |
| AWS IAM Access Analyzer | Aggregate all analyzers and access previews |
| AWS IoT Analytics | Aggregate all messages and data store queries |
| AWS IoT Core | Aggregate all messages and connected device minutes |
| AWS IoT Device Defender | Aggregate all device audits and detect evaluations |
| AWS IoT Device Management | Aggregate all fleet provisioning and remote actions |
| AWS IoT Events | Aggregate all detector model evaluations |
| AWS IoT Greengrass | Aggregate all connected core devices |
| AWS IoT SiteWise | Aggregate all asset models and property values |
| AWS Key Management Service | Aggregate all keys and API requests |
| AWS Lake Formation | Aggregate all data access requests |
| AWS Mainframe Modernization | Aggregate all compute hours |
| AWS Migration Hub Refactor Spaces | Aggregate all traffic units |
| AWS Network Firewall | Aggregate all firewall endpoints and traffic processed |
| AWS Payment Cryptography | Aggregate all cryptographic operations |
| AWS Private Certificate Authority | Aggregate all certificates issued |
| AWS Resilience Hub | Aggregate all resources assessed |
| AWS Secrets Manager | Aggregate all secrets and API calls |
| AWS Security Hub | Aggregate all accounts and finding ingestion volume |
| AWS Service Catalog | Aggregate all API calls |
| AWS Shield | One entry (Standard is free; Advanced is a flat monthly fee per organization) |
| AWS SimSpace Weaver | Aggregate all simulation compute hours |
| AWS Snowball | Separate entries per device type (Snowball Edge Storage Optimized, Compute Optimized, etc.) if ordering multiple types — otherwise one entry |
| AWS Step Functions | Aggregate all state transitions |
| AWS Systems Manager | Aggregate all managed nodes, Automation steps, and Parameter Store API calls |
| AWS WAF | Aggregate all web ACLs, rules, and requests |
| AWS X-Ray | Aggregate all traces recorded and retrieved |

---

## Quick Reference: Services Most Likely to Require Multiple Entries

The following services are the most common cases where an AI agent will need to add multiple entries
based on real-world estimation scenarios:

1. **Amazon EC2** — different instance types in the same estimate (most common case)
2. **Amazon Bedrock** — different foundation models with different token pricing
3. **Amazon RDS** (all variants) — different instance classes for different databases
4. **Amazon ElastiCache** — different cache node types
5. **Amazon SageMaker** — training vs inference vs processing, each with its own instance type
6. **Amazon WorkSpaces** — different bundles (Value, Standard, Power, Graphics)
7. **Elastic Load Balancing** — ALB vs NLB vs Gateway LB
8. **Amazon EBS** — different volume types (gp3, io2, st1)
9. **Amazon S3** — different storage classes (Standard, IA, Glacier)
10. **Amazon OpenSearch Service** — data nodes, dedicated master nodes, and UltraWarm nodes
