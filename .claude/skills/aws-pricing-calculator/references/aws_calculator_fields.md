# AWS Pricing Calculator — Service Configuration Fields

This document lists every configuration field for each service in the AWS Pricing Calculator.
Use it to determine what values an AI agent needs to supply when creating a cost estimate.

**Common fields on every service (not repeated below):**
- **Description** (text) — Optional label for the estimate
- **Location type** (dropdown) — this should always be set to `Region`
- **Region** (dropdown) — AWS region, which should always be set to `Asia Pacific (Sydney)`

**Field types:**
- `text` / `number` — free-form text or numeric input
- `dropdown` / `select` — choose from a list of options
- `radio` — choose exactly one option
- `checkbox` / `checkbox-group` — enable/disable or multi-select
- `toggle` — on/off switch
- `textarea` — multi-line text

**Total services:** 159

---

## Amazon API Gateway
_Slug: `APIGateway`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| HTTP API requests units | dropdown |  |
| Requests | number | e.g. `Enter number of HTTP API requests in units selected` |
| Unit | dropdown |  |
| Average size of each request | text |  |
| Value | number | e.g. `Enter amount` |
| REST API request units | dropdown |  |
| Cache memory size (GB) | dropdown |  |
| WebSocket message units | dropdown |  |
| Messages | number | e.g. `Enter number of WebSocket messages in units selected` |
| Average message size | text |  |
| Average connection duration | text |  |
| Average connection rate | text |  |

---

## Amazon AppFlow
_Slug: `Appflow`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of flows | number | e.g. `Enter a number` |
| Unit | dropdown |  |
| Destination for flow | dropdown |  |
| Volume of data per flow | number | e.g. `Enter amount` |

---

## Amazon Athena
_Slug: `Athena`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Total number of queries | number | e.g. `Enter a number` |
| Unit | dropdown |  |
| Amount of data scanned per query | number | e.g. `Enter amount` |
| Number of DPUs | text | e.g. `Enter amount` |
| Length of time capacity is active | text |  |
| Value | number | e.g. `Enter duration` |
| Total number of spark sessions | number | e.g. `Enter a number` |
| Code execution per session | number | e.g. `Enter code execution per session (DPU-hour)` |

---

## Amazon Augmented AI
_Slug: `a2i`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of reviewed images per month with Amazon Rekognition and Amazon Augmented AI | number | e.g. `Enter the amount` |
| Unit | dropdown |  |
| Number of reviewed pages per month with Amazon Textract and Amazon Augmented AI | number | e.g. `Enter the amount` |
| Number of reviewed objects per month with a Custom Model and Amazon Augmented AI | number | e.g. `Enter the amount` |

---

## Amazon Aurora MySQL-Compatible
_Slug: `AuroraMySQL`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Aurora MySQL Cluster Configuration Option | dropdown |  |
| Nodes | text |  |
| Utilization | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Instance Family | dropdown |  |
| Pricing Model | dropdown |  |
| Would you be creating an RDS Proxy with the database? | dropdown |  |
| Storage amount | text |  |
| Baseline IO rate | text |  |
| Peak IO rate | text |  |
| Duration of peak IO activity | text |  |
| Would you be enabling Database Insights with the database? | dropdown |  |
| Retention period for performance insights | dropdown |  |
| Do you plan on running an Extended Support major version (e.g. MySQL 5.7 or higher)? | dropdown |  |
| Number of hours running on Amazon RDS Extended Support | number |  |
| Additional backup storage | number | e.g. `Enter amount` |
| Total Size of Backup Processed for Export (GB) | number |  |
| Average statements | number | e.g. `Enter query count` |
| Change records per statement | text | e.g. `Enter amount` |
| Target Backtrack window | text |  |
| Aurora MySQL Cluster Configuration Options | dropdown |  |
| Aurora Serverless Version | dropdown |  |
| Number of Aurora Capacity Units (ACUs) | number | e.g. `Enter amount` |
| Aurora MySQL Serverless Version | dropdown |  |
| Database Engine | dropdown |  |

---

## Amazon Aurora PostgreSQL-Compatible DB
_Slug: `AuroraPostgreSQL`_

> **Configuration prerequisite:** Click the radio button labelled **"Aurora Serverless PostgreSQL-Compatible Edition NEW"** before filling any other fields.
> **Unit tip:** For "Baseline IO rate" and "Peak IO rate", change the Unit dropdown to **"per month"** for a more meaningful estimate.

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Aurora PostgreSQL Cluster Configuration Option | dropdown |  |
| Quantity | text |  |
| Utilization | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Pricing model | dropdown |  |
| Would you be creating an RDS Proxy with the database? | dropdown |  |
| Storage amount | text |  |
| Baseline IO rate | text |  |
| Peak IO rate | text |  |
| Duration of peak IO activity | text |  |
| Would you be enabling Database Insights with the database? | dropdown |  |
| Retention period for performance insights | dropdown |  |
| Do you plan on running an Extended Support major version (PostgreSQL 11 or higher)? | dropdown |  |
| Please choose the pricing year for RDS Extended Support (Pricing in year 3 is higher than the pricing in the first 2 years) | dropdown |  |
| Number of hours running on Amazon RDS Extended Support | number |  |
| Additional backup storage | number | e.g. `Enter amount` |
| Total Size of Backup Processed for Export (GB) | number |  |
| Aurora Serverless Version | dropdown |  |
| Number of Aurora Capacity Units (ACUs) | number | e.g. `Enter amount` |
| Aurora PostgreSQL Cluster Configuration Options | dropdown |  |
| Aurora PostgreSQL Serverless Version | dropdown |  |
| Database Engine | dropdown |  |

---

## Amazon Bedrock
_Slug: `bedrock`_

> **Model provider toggles:** Enable the toggle for **Anthropic** (covers all Claude models); disable the toggle for **Amazon** unless you are pricing Nova or Titan models specifically.
> **Inference route:** Always select **"In Region"** from the "Select the inference route" dropdown.

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Select your inference route | dropdown |  |
| Select your inference type | dropdown |  |
| Select Model | dropdown |  |
| Selected Model | dropdown |  |
| Average requests per minute | text |  |
| Hours per day at this rate | text |  |
| Average input tokens per request | text |  |
| Average output tokens per request | text |  |
| Do you want to estimate with image as input? | dropdown |  |
| Do you want to estimate with prompt caching enabled? | dropdown |  |
| Select the inference route | dropdown |  |
| Select the inference type | dropdown |  |
| Location Selection | dropdown |  |
| Tier Selection | dropdown |  |

---

## Amazon Bedrock AgentCore
_Slug: `bedrockagentcore`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of agent sessions per month | text |  |
| Average Session Duration (seconds) | text |  |
| I/O Wait Time (%) | number |  |
| Average vCPU excluding I/O wait time | text |  |
| Average Session Memory (in GB) | text |  |
| Total Number of tools defined | text |  |
| Average number of Search API requests invoked per session | text |  |
| Average number of tool invocations per session | text |  |
| Average tokens requested per Tool use | text |  |
| Average tokens per user | text |  |
| vCPU per Browser Session | text |  |
| Memory per Browser Session (GB) | text |  |
| vCPU per Code Interpreter Session | text |  |
| Memory per Code Interpreter Session (GB) | text |  |
| Average number of turns per session (real time) | text |  |
| Observability vended logs ingested (GB/month) | text |  |
| Value | number | e.g. `Enter the amount` |
| Unit | dropdown |  |
| Observability spans ingested (GB/month) | text |  |

---

## Amazon CloudFront
_Slug: `CloudFront`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Free Plan | text | e.g. `Enter quantity` |
| Pro Plan | text | e.g. `Enter quantity` |
| Business Plan | text | e.g. `Enter quantity` |
| Premium Plan | text | e.g. `Enter quantity` |
| Data transfer out to internet | text |  |
| Value | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Data transfer out to origin | text |  |
| Number of requests (HTTPS) | text |  |

---

## Amazon CloudWatch
_Slug: `CloudWatch`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Metrics (includes detailed and custom metrics) | text | e.g. `Enter the amount` |
| GetMetricData: Number of metrics requested | text | e.g. `Enter the amount` |
| GetMetricWidgetImage: Number of metrics requested | text | e.g. `Enter the amount` |
| Number of other API requests | text | e.g. `Enter the amount` |
| Number of vCPUs monitored by Database Insights | number | e.g. `Enter a number` |
| Unit | dropdown |  |
| Number of Aurora Capacity Units (ACUs) monitored by Database Insights | number | e.g. `Enter a number` |
| Standard Logs: Data Ingested | number | e.g. `Enter the amount` |
| Infrequent Access Logs: Data Ingested | number | e.g. `Enter the amount` |
| Standard Logs Delivered to CloudWatch Logs | text |  |
| Value | number | e.g. `Enter the amount` |
| Infrequent Access Logs Delivered to CloudWatch Logs | number | e.g. `Enter the amount` |
| Log Storage/Archival (Standard and Vended Logs) | dropdown |  |
| Logs Delivered to S3: Data Ingested | text |  |
| Logs Delivered to S3: Format Converted to Apache Parquet | dropdown |  |
| Expected Logs Data scanned | number | e.g. `Enter the amount` |
| Number of Dashboards | text | e.g. `Enter the amount` |
| Number of Standard Resolution Alarm Metrics | text | e.g. `Enter the amount` |
| Number of High Resolution Alarm Metrics | text | e.g. `Enter the amount` |
| Number of composite alarms | text | e.g. `Enter the amount` |
| Number of alarms defined with a Metrics Insights query | text | e.g. `Enter the amount` |
| Average number of metrics scanned by each Metrics Insights query | text | e.g. `Enter the amount` |
| Number of Canary runs | text | e.g. `Enter the amount` |
| Number of Contributor Insights rules for CloudWatch | text | e.g. `Enter the amount` |
| Total number of matched log events for CloudWatch | number | e.g. `Enter the amount` |
| Number of Contributor Insights rules for DynamoDB | text | e.g. `Enter the amount` |
| Total number of events for DynamoDB | number | e.g. `Enter the amount` |
| Number of Lambda functions | text | e.g. `Enter the amount` |
| Number of requests per function | number | e.g. `Enter the amount` |
| Monthly visits to your web application | text | e.g. `Enter the amount` |
| Number of web RUM events per visit | text | e.g. `Enter the amount` |
| Web sampling rate | number | e.g. `Enter the amount` |
| Monthly visits to your mobile applications | text | e.g. `Enter the amount` |
| Number of mobile OTEL events and spans or spans per visit | text | e.g. `Enter the amount` |
| Mobile sampling rate | number | e.g. `Enter the amount` |
| Number of monitored resources | number | e.g. `Enter number of monitored resources` |
| Number of city-networks to be monitored | number | e.g. `Enter number of city-networks to be monitored` |
| Volume of incoming requests | number | e.g. `Enter the volume of incoming requests` |
| Volume of outgoing requests to dependencies | number | e.g. `Enter the volume of outgoing requests` |
| Number of Service level objectives (SLO) | text | e.g. `Enter the amount` |
| Service level indicator metric period (minutes) | text | e.g. `Enter the Service level indicator metric period in minutes` |
| Application Signals: Data Ingested | text |  |
| Number of spans indexed as X-Ray trace summaries | text | e.g. `Enter the amount` |

---

## Amazon CodeGuru Reviewer
_Slug: `CodeGuruReviewer`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Total number of repositories | text | e.g. `Enter number of repositories` |
| Average lines of code (LOC) per repository | text | e.g. `Enter LOC per repository` |
| Do you plan to run additional full repository scans? | dropdown |  |

---

## Amazon Cognito
_Slug: `Cognito`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of monthly active users (MAU) | text | e.g. `Enter the amount` |
| Advanced security features | dropdown |  |
| Number of token requests | text | e.g. `Enter the amount` |
| Number of app clients | text | e.g. `Enter the amount` |
| Optimization Rate for Token Requests | number |  |
| Optimization Rate for App Clients | number |  |
| Additional RPS Requested | text |  |
| Duration Requested | text |  |

---

## Amazon Comprehend
_Slug: `amazon_comprehend`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Type of API call | dropdown |  |
| Number of documents asynchronous | text | e.g. `Enter the total number of text documents to be analyzed` |
| Average characters in a document asynchronous | text | e.g. `Enter average number of characters per text document` |
| Number of documents | text | e.g. `Enter the total number of text documents to be analyzed` |
| Average characters in a document | text | e.g. `Enter average number of characters per text document` |
| Model training run time | text |  |
| Value | number | e.g. `Enter time to train model` |
| Unit | dropdown |  |
| Model retention | text | e.g. `Enter number of models you plan to retain per month` |
| Documents | text | e.g. `Enter number of documents` |
| Characters | text | e.g. `Enter average number of characters per document` |
| Documents/min | text | e.g. `Average number of documents to be categorized per minute` |
| Duration for provisioned endpoint | text |  |
| Jobs per month | text | e.g. `Enter the total number of jobs per month` |
| Number of event types | text | e.g. `Enter the total number event types` |

---

## Amazon Comprehend Medical
_Slug: `amazon_comprehend_medical`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Type of API call | dropdown |  |
| Number of text (utf-8) documents (NERe) | text | e.g. `Enter the total number of text (utf-8) documents to be analyzed` |
| Average characters in a document (NERe) | text | e.g. `Enter average number of characters per text (utf-8) document` |
| Number of text (utf-8) documents (PHId) | text | e.g. `Enter the total number of text (utf-8) documents to be analyzed` |
| Average characters in a document (PHId) | text | e.g. `Enter average number of characters per text (utf-8) document` |
| Number of text (utf-8) documents (ICD-10-CM) | text | e.g. `Enter the total number of text (utf-8) documents to be analyzed` |
| Average characters in a document (ICD-10-CM) | text | e.g. `Enter average number of characters per text (utf-8) document` |
| Number of text (utf-8) documents (SNOMED CT) | text | e.g. `Enter the total number of text (utf-8) documents to be analyzed` |
| Average characters in a document (SNOMED CT) | text | e.g. `Enter average number of characters per text (utf-8) document` |
| Number of text (utf-8) documents (RxNORM) | text | e.g. `Enter the total number of text (utf-8) documents to be analyzed` |
| Average characters in a document (RxNORM) | text | e.g. `Enter average number of characters per text (utf-8) document` |

---

## Amazon Data firehose
_Slug: `KinesisDataFirehose`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Source Type | dropdown |  |
| Data records units | dropdown |  |
| Number of records for data ingestion | number | e.g. `Enter number of records in units selected` |
| Unit | dropdown |  |
| Record size | text |  |
| Value | number | e.g. `Enter amount` |
| Data format conversion (optional) | dropdown |  |
| Dynamic Partitioning (Add On) | dropdown |  |
| Number of subnets for VPC delivery | text | e.g. `Enter number of subnets` |
| Average ratio of data processed to VPC vs data ingested | text | e.g. `Enter ratio` |

---

## Amazon Detective
_Slug: `detective`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Data ingested from AWS CloudTrail, Amazon VPC Flow Logs, Amazon GuardDuty (per account, per region) | number | e.g. `Enter the volume of Data ingested from AWS CloudTrail, Amazon VPC Flow Logs, Amazon GuardDuty` |
| Unit | dropdown |  |

---

## Amazon DocumentDB (with MongoDB compatibility)
_Slug: `DocumentDB`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| DocumentDB Cluster Configuration Option | dropdown |  |
| Quantity | text |  |
| Server utilization | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Pricing model | dropdown |  |
| Storage | text |  |
| I/Os | text |  |
| Number of Shards | text |  |
| Number of vCPUs per Node (for all Nodes in shard) | dropdown |  |
| Number of Nodes per shard | text |  |
| Number of DocumentDB Capacity Units (DCUs) | text | e.g. `e.g., 5` |
| Duration | text |  |

---

## Amazon DynamoDB
_Slug: `DynamoDB`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Table class | dropdown |  |
| Data storage size | number | e.g. `Enter the total for all tables and indexes` |
| Unit | dropdown |  |
| Average item size (all attributes) | number | e.g. `Enter average item size` |
| Standard writes | number | e.g. `Enter the percentage` |
| Transactional writes | number | e.g. `Enter the percentage` |
| Number of writes | number | e.g. `Enter the number of writes` |
| Eventually consistent percentage | number | e.g. `Enter the percentage` |
| Strongly consistent percentage | number | e.g. `Enter the percentage` |
| Transactional percentage | number | e.g. `Enter the percentage` |
| Number of reads | number | e.g. `Enter the number of reads` |
| Percentage of Non-transactional writes | number | e.g. `Enter the percentage` |
| Baseline write rate | text |  |
| Value | number | e.g. `Enter the number of writes` |
| Peak write rate | text |  |
| Duration of peak write activity | text |  |
| Percentage of baseline writes covered by reserved capacity | number | e.g. `Enter the percentage` |
| Write reserved capacity term | dropdown |  |
| Baseline read rate | text |  |
| Peak read rate | text |  |
| Duration of peak read activity | text |  |
| Percentage of baseline reads covered by reserved capacity | number | e.g. `Enter the percentage` |
| Read reserved capacity term | dropdown |  |
| DAX nodes | text |  |
| Number of DynamoDB Streams GetRecord API requests | number | e.g. `Enter the number` |
| On-demand backup data storage | number | e.g. `Enter the size` |
| Point-In-Time Recovery (PITR) data storage | number | e.g. `Enter the size` |
| Table data restored | number | e.g. `Enter the size` |
| Average write size | number | e.g. `Enter amount` |
| Full export to Amazon S3 | text |  |
| Incremental export to Amazon S3 | text |  |
| Uncompressed source file size for Import from Amazon S3 | number | e.g. `Enter amount` |
| Percentage of Transactional writes Enter the percentage | number | e.g. `Enter the percentage` |

---

## Amazon EC2
_Slug: `ec2-enhancement`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Tenancy | dropdown |  |
| Operating system | dropdown |  |
| Workloads | text |  |
| Number of instances | number | e.g. `Enter amount` |
| Search instance type | text | e.g. `Search by instance name or filter by keyword` |
| Instance family | dropdown |  |
| vCPUs | dropdown |  |
| Memory (GiB) | dropdown |  |
| Network performance | dropdown |  |
| Compute Savings Plans | radio |  |
| 1 year | radio |  |
| 3 year | radio |  |
| No upfront | radio |  |
| Partial upfront | radio |  |
| All upfront | radio |  |
| EC2 Instance Savings Plans | radio |  |
| On-Demand | radio |  |
| Spot Instances | radio |  |
| Standard Reserved Instances | radio |  |
| Convertible Reserved Instances | radio |  |
| Storage for each EC2 instance | dropdown |  |
| General Purpose SSD (gp3) - IOPS | text | e.g. `Enter amount of IOPS per volume` |
| General Purpose SSD (gp3) - Throughput | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Storage amount | number | e.g. `Enter amount` |
| Snapshot Frequency | dropdown |  |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Intra-Region Data Transfer | text |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |
| Enter any placeholder cost such as Licensing to add to your estimate | text |  |
| Search instance types Search by instance name or filter by keyword | text | e.g. `Search by instance name or filter by keyword` |
| Usage | number |  |
| Assume percentage discount for my estimate | number |  |
| Enable monitoring | checkbox |  |

---

## Amazon EKS
_Slug: `EKS`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of EKS Clusters | text |  |
| Number of Argo CD capabilities | text |  |
| Number of Argo CD Applications per Argo CD capability | text |  |
| Number of ACK capabilities | text |  |
| Number of ACK resources per ACK capability | text |  |
| Number of KRO capabilities | text |  |
| Number of KRO RGD instances managed per KRO capability | text |  |
| Number of hybrid nodes | number |  |
| Unit | dropdown |  |
| Number of vCPU per hybrid node | text |  |

---

## Amazon Elastic Block Store (EBS)
_Slug: `EBS`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of volumes | text | e.g. `Enter amount` |
| Average duration of volume | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Storage for each EC2 instance | dropdown |  |
| Storage amount per volume | number | e.g. `Enter amount` |
| Snapshot Frequency | dropdown |  |
| Amount changed per snapshot | number | e.g. `Enter amount` |
| Number of snapshots to restore | text | e.g. `Enter amount` |
| Number of GetSnapshotBlock API requests | text |  |
| Value | number | e.g. `Enter the amount` |
| Number of LIST API requests | text |  |
| Number of PutSnapshotBlock API requests | text |  |

---

## Amazon Elastic Container Registry
_Slug: `ECR`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Amount of data stored | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |

---

## Amazon Elastic File System (EFS)
_Slug: `EFS`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Choose the throughput mode of your file system | dropdown |  |
| Desired Storage Capacity | text |  |
| Value | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Infrequent Access storage - Percentage of data that is accessed multiple times within a few months | number |  |
| Archive storage - Percentage of data that is accessed once a year | number |  |
| Infrequent Access Tiering | number | e.g. `Enter amount` |
| Infrequent Access Read | number | e.g. `Enter amount` |
| Archive Access Tiering | number | e.g. `Enter amount` |
| Archive Access Read | number | e.g. `Enter amount` |
| Read Data Transferred | text |  |
| Write Data Transferred | text |  |
| Percentage of data that is frequently accessed | number |  |
| Infrequent Access requests | text |  |
| Provisioned Throughput | text |  |

---

## Amazon Elastic Graphics
_Slug: `ElasticGraphics`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of nodes | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Unit | dropdown |  |

---

## Amazon Elastic VMware Service
_Slug: `evs`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Instances | text |  |
| Instance Type | dropdown |  |

---

## Amazon ElastiCache
_Slug: `ElastiCache`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Engine | dropdown |  |
| Average cache data size (in GB) | text | e.g. `Enter average cache data size` |
| Average simple request rate | number | e.g. `Enter average request rate` |
| Unit | dropdown |  |
| Average data transferred per request [KBs] | text | e.g. `Enter average cache data size` |
| Pricing model | dropdown |  |
| Nodes | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Cache Node Type | dropdown |  |

---

## Amazon EMR
_Slug: `amazon_emr`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of master EMR nodes | text |  |
| EC2 instance | dropdown |  |
| Utilization | number |  |
| Unit | dropdown |  |
| Number of core EMR nodes | text |  |
| Number of task EMR nodes | text |  |
| Number of vCPU per hour | text |  |
| Amount of memory per hour (GB) | text |  |
| Job runtime | number |  |
| Number of vCPUs per job run | text | e.g. `Enter number of vCPUs per job run` |
| Amount of memory per job run (GB) | text | e.g. `Enter memory (GB) per job run` |
| Total ephemeral storage per job run (GB) | text | e.g. `Enter ephemeral storage (GB) per job run` |

---

## Amazon EventBridge
_Slug: `eventbridge`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Size of the payload | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Number of AWS management events | number | e.g. `Enter amount` |
| Number of AWS opt-in data events | number | e.g. `Enter amount` |
| Number of custom events | number | e.g. `Enter amount` |
| Number of partner events | number | e.g. `Enter amount` |
| What type of events were ingested? | dropdown |  |
| Number of events delivered to another event bus | number | e.g. `Enter amount` |
| Number of events delivered to a service in the same account | number | e.g. `Enter amount` |
| Number of events delivered to a service in a different account | number | e.g. `Enter amount` |
| Number of invocations | number | e.g. `Enter amount` |
| Number of events | number | e.g. `Enter amount` |
| Number of replayed events | number | e.g. `Enter amount` |
| Number of requests | number | e.g. `Enter amount` |

---

## Amazon File Cache
_Slug: `filecache`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Throughput capacity | dropdown |  |
| Storage capacity | text |  |
| Value | number | e.g. `Enter amount` |
| Unit | dropdown |  |

---

## Amazon FinSpace Dataset Browser
_Slug: `FinSpace`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of users | text |  |
| Size of data to be stored | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Total time spent: Small cluster (across all users) | number |  |
| Total time spent: Medium cluster (across all users) | number |  |
| Total time spent: Large cluster (across all users) | number |  |
| Total time spent: X-Large cluster (across all users) | number |  |
| Total time spent: XX-Large cluster (across all users) | number |  |

---

## Amazon Forecast
_Slug: `forecast`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Data imported | number | e.g. `Enter the volume of Data imported` |
| Unit | dropdown |  |
| Training hours | text |  |
| Value | number |  |
| Unique number of items | text |  |
| Number of forecast horizon data points | text |  |
| Number of quantiles | text |  |
| Forecasting frequency | number |  |

---

## Amazon Fraud Detector
_Slug: `frauddetector`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Event data processed and stored | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Number of model versions | text |  |
| Training time per model version in hours | text |  |
| Number of active model versions | text |  |
| Number of monthly predictions with Online Fraud Insights (OFI) model type | text |  |
| Number of monthly predictions with Transaction Fraud Insights (TFI) model type | text |  |
| Number of monthly predictions with rules only (no ML model) | text |  |

---

## Amazon FSx for Lustre
_Slug: `FSxForLustre`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Storage Type | dropdown |  |
| Cache Type | dropdown |  |
| Throughput Capacity | dropdown |  |
| Storage capacity | text |  |
| Value | number | e.g. `Enter the amount of storage` |
| Unit | dropdown |  |
| Metadata IOPS (optional) | text | e.g. `Enter the amount of Metadata IOPS` |
| Data Compression savings | number |  |
| Backup storage | text |  |
| Intelligent-Tiering storage used | text |  |
| Frequent Access Tier | number |  |
| Infrequent Access Tier | number |  |
| Archive Instant Access Tier | number |  |
| Savings from compression | number |  |
| Metadata IOPS | dropdown |  |
| SSD read cache | dropdown |  |
| Average read requests | number | e.g. `Enter amount` |
| Average write requests | number | e.g. `Enter amount` |
| Per unit Storage throughput | dropdown |  |

---

## Amazon FSx for NetApp ONTAP
_Slug: `FSxForNetAppOntap`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Choose Deployment Type | dropdown |  |
| Desired storage capacity | text |  |
| Value | number | e.g. `Enter the amount of storage` |
| Unit | dropdown |  |
| Percentage of data on SSD storage | number |  |
| Savings from compression & deduplication | number |  |
| Desired additional SSD IOPS | text | e.g. `Enter amount of IOPS per month` |
| Desired aggregate throughput | text |  |
| Read requests to capacity pool storage | number | e.g. `Enter amount of read requests` |
| Write requests to capacity pool storage | number | e.g. `Enter amount of write requests` |
| Backup storage | text |  |

---

## Amazon FSx for OpenZFS
_Slug: `FSxForOpenZFS`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Desired storage capacity | text |  |
| Value | number | e.g. `Enter the amount of storage` |
| Unit | dropdown |  |
| Savings from compression | number |  |
| Desired aggregate throughput | text |  |
| Desired aggregate IOPS | text | e.g. `Enter amount` |
| Backup storage | text |  |
| Intelligent-Tiering Storage used | text |  |
| Frequent Access Tier | number |  |
| Infrequent Access Tier | number |  |
| Archive Instant Access Tier | number |  |
| SSD Read Cache | dropdown |  |
| Average read requests | number | e.g. `Enter amount` |
| Average write requests | number | e.g. `Enter amount` |

---

## Amazon FSx for Windows File Server
_Slug: `FSx`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Storage Type | dropdown |  |
| Desired storage capacity | text |  |
| Value | number | e.g. `Enter the amount of storage` |
| Unit | dropdown |  |
| Deduplication savings | number |  |
| Provisioned SSD IOPS | dropdown |  |
| Desired aggregate throughput | text |  |
| Backup storage | text |  |

---

## Amazon GameLift Servers
_Slug: `GameLiftServers`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Peak concurrent players (peak CCU) | text | e.g. `Enter the number of Peak Concurrent Players (peak CCU) in the region` |
| Game sessions per instance | text | e.g. `Enter the number of game sessions per instance` |
| Players per game session | text | e.g. `Enter the number of players per game session` |
| Instance idle buffer % | number |  |
| Spot instance % | number |  |
| Operating system | dropdown |  |
| DTO estimate type | dropdown |  |
| DTO per player | text |  |
| Value | number | e.g. `Enter estimated data transfer out per player per second` |
| Unit | dropdown |  |

---

## Amazon GameLift Streams
_Slug: `GameLiftStreams`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Estimated Daily Active Users | text | e.g. `Enter amount` |
| Estimated stream hours per user | number | e.g. `Enter the amount` |
| Unit | dropdown |  |

---

## Amazon GuardDuty
_Slug: `guardduty`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| AWS CloudTrail Management Event Analysis | number | e.g. `Enter the number of management events` |
| Unit | dropdown |  |
| EC2 VPC Flow Log Analysis | number | e.g. `Enter the volume for VPC flow logs per month` |
| EC2 DNS Query Log Analysis | number | e.g. `Enter the volume for DNS Query logs per month` |
| AWS CloudTrail S3 Data Event Analysis | number | e.g. `Enter the number of S3 data events` |
| Amazon EKS Audit Logs Analysis | number | e.g. `Enter the number of Kubernetes Audit Logs events` |
| EBS Volume Data Scan Analysis | number | e.g. `Enter the amount of data scanned from EBS volumes per month` |
| Total Size of S3 Objects scanned per month | number | e.g. `Enter the total size of S3 objects scanned per month` |
| Number of PUT requests monitored per month | number | e.g. `Enter the number of PUT requests monitored per month` |
| Enter the amount of data scanned from EBS snapshots per month | number | e.g. `Enter the amount of data scanned from EBS snapshots per month` |
| Enter the amount of data scanned from EC2 AMI per month | number | e.g. `Enter the amount of data scanned from EC2 AMI per month` |
| Enter the amount of data scanned from S3 Recovery Point per month | number | e.g. `Enter the amount of data scanned from S3 Recovery Point per month` |
| RDS provisioned instance vCPU | number | e.g. `Enter the number of protected provisioned instance vCPUs per month` |
| Aurora Serverless v2 instances ACUs | number | e.g. `Enter the number of protected Aurora Serverless v2 instances ACUs per month` |
| Lambda VPC Flow Log Analysis | number | e.g. `Enter the volume for VPC flow logs per month` |
| Amazon EKS Runtime Monitoring Analysis | number | e.g. `Enter the number of monitored EKS instance vCPUs per month` |
| Amazon ECS Runtime Monitoring Analysis | number | e.g. `Enter the number of monitored ECS instance vCPUs per month` |
| Amazon EC2 Runtime Monitoring Analysis | number | e.g. `Enter the number of monitored EC2 instance vCPUs per month` |

---

## Amazon Healthlake
_Slug: `HealthLake`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Additional Data Storage | text | e.g. `Enter Storage Amount in GB` |
| Total Number Of Queries per Month | number | e.g. `Enter Number of Queries` |
| Unit | dropdown |  |
| Number Of NLP Characters | number | e.g. `Enter Number of Characters` |
| Exported Data per GB | text | e.g. `Enter Export Amount in GB` |
| Number of notifications to Amazon EventBridge | number | e.g. `Enter Number of Notifications` |
| Number of notifications to REST-Hook | number | e.g. `Enter Number of Notifications` |

---

## Amazon Inspector
_Slug: `Inspector`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Average* No. of EC2 instances scanned per month | text | e.g. `Enter a number` |
| Total number of newly pushed container images per month | text | e.g. `Enter a number` |
| Total number of automated rescans per image per month | text | e.g. `Enter a number` |
| Average number of Lambda functions scanned in a month | text | e.g. `Enter a number` |
| Total number of repositories | text | e.g. `Enter a number` |
| Number of SAST periodic scans per repository per month | text | e.g. `Enter a number` |
| Number of SCA periodc scans per repository per month | text | e.g. `Enter a number` |
| Number of IaC periodic scans per repository per month | text | e.g. `Enter a number` |
| Total Number of on-demand scans (across each scan-type including SAST, SCA and IaC) per repository per month | text | e.g. `Enter a number` |
| Total number of change-based scans (across each scan-type including SAST, SCA, IaC) per repository per month (including pull request/merge request or push) | text | e.g. `Enter a number` |

---

## Amazon Kendra
_Slug: `Kendra`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Amazon Kendra Edition | dropdown |  |

---

## Amazon Keyspaces
_Slug: `keyspaces`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Storage | text |  |
| Value | number | e.g. `Amount of storage` |
| Unit | dropdown |  |
| Number of writes | text |  |
| LOCAL_ONE reads | number |  |
| LOCAL_QUORUM reads | number |  |
| Number of reads | text |  |
| Number of TTL delete operations | text |  |
| Pricing model | dropdown |  |
| Baseline write rate | text |  |
| Peak write rate | text |  |
| Duration of peak write activity | text |  |
| Baseline read rate | text |  |
| Peak read rate | text |  |
| Duration of peak read activity | text |  |
| Total number of Keyspaces CDC GetRecord API requests | number | e.g. `Enter a number` |

---

## Amazon Kinesis Data Streams
_Slug: `KinesisDataStreams`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of records | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Average record size | text |  |
| Value | number | e.g. `Enter amount` |
| Number of Consumer Applications | text | e.g. `Enter the amount` |
| Number of days for data retention | text |  |
| Number of Enhanced fan-out consumers | text | e.g. `Enter the amount` |
| Data retention needed | text |  |
| Buffer for growth and to absorb un-expected peaks | number |  |
| Duration of data retention | text |  |

---

## Amazon Kinesis Video Streams
_Slug: `KinesisVideoStreams`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of devices | text | e.g. `Enter number of cameras` |
| Average bitrate | text |  |
| Value | number | e.g. `Enter bitrate` |
| Unit | dropdown |  |
| Duration of video streamed to Amazon Kinesis Video Streams (per device) | text |  |
| Duration of video playback over HLS or MPEG-DASH (per camera) | number | e.g. `Enter amount` |
| Duration of video consumed by other applications (per camera) | number | e.g. `Enter amount` |
| Number of WebRTC sessions (per camera) | text |  |
| Average length of each WebRTC session (for live view) | number | e.g. `Enter amount` |
| TURN Usage | number | e.g. `Enter the percentage` |
| Amount of media streamed over WebRTC for ingestion | text |  |
| Average retention for video | number | e.g. `Enter amount` |
| Images extracted per camera (1080p resolution stream or lower) | number |  |
| Images extracted per camera (greater than 1080p resolution stream) | number |  |

---

## Amazon Lightsail
_Slug: `Lightsail`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of servers | text |  |
| Operating system | dropdown |  |
| Server utilization | number |  |
| Unit | dropdown |  |
| Number of databases | text |  |
| High Availability | dropdown |  |
| Database utilization | number |  |
| Number of containers | text |  |
| Container utilization | number |  |
| Number of Bundles | text | e.g. `Enter number of bundles` |
| Storage Capacity Quota | dropdown |  |
| Data Transfer Quota | dropdown |  |
| Additional storage amount | text |  |
| Value | number | e.g. `Enter amount` |
| CDN bundle subscription | dropdown |  |
| Load Balancer usage | number |  |
| Block storage amount | number | e.g. `Enter amount` |
| Number of snapshots | number |  |
| Data stored per snapshot | number | e.g. `Enter amount` |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Intra-Region Data Transfer | text |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |

---

## Amazon Location Service
_Slug: `amazon_location_service`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Dynamic Maps | number | e.g. `Enter number of Dynamic Map tiles retrieved` |
| Unit | dropdown |  |
| Static Maps | number | e.g. `Enter number of Static Map tiles retrieved` |
| Autocomplete - Label | number | e.g. `Enter number of Label Autocomplete requests` |
| Autocomplete - Core | number | e.g. `Enter number of Core Autocomplete requests` |
| Suggest - Label | number | e.g. `Enter number of Label Suggest requests` |
| Suggest - Core | number | e.g. `Enter number of Core Suggest requests` |
| Geocode - Core | number | e.g. `Enter number of Core Geocode requests` |
| Geocode - Advanced | number | e.g. `Enter number of Advanced Geocode requests` |
| Geocode - Stored | number | e.g. `Enter number of Stored Geocode requests` |
| GetPlace - Core | number | e.g. `Enter number of Core GetPlace requests` |
| GetPlace - Advanced | number | e.g. `Enter number of Advanced GetPlace requests` |
| GetPlace - Stored | number | e.g. `Enter number of Stored GetPlace requests` |
| Search Text - Core | number | e.g. `Enter number of Core Search Text requests` |
| Search Text - Advanced | number | e.g. `Enter number of Advanced Search Text requests` |
| Search Text - Stored | number | e.g. `Enter number of Stored Search Text requests` |
| Search Nearby - Core | number | e.g. `Enter number of Core Search Nearby requests` |
| Search Nearby - Advanced | number | e.g. `Enter number of Advanced Search Nearby requests` |
| Search Nearby - Stored | number | e.g. `Enter number of Stored Search Nearby requests` |
| Number of origins | text | e.g. `Enter the number of orgins.` |
| Number of destinations | text | e.g. `Enter the number of destinations.` |
| Route Calls: Core | number | e.g. `Enter number of Core Route Calls` |
| Route Calls: Advanced | number | e.g. `Enter number of Advanced Route Calls` |
| Routes Calculated - Core | number | e.g. `Enter number of Core Routes Calculated` |
| Routes Calculated - Advanced | number | e.g. `Enter number of Advanced Routes Calculated` |
| Routes Calculated - Premium | number | e.g. `Enter number of Premium Routes Calculated` |
| Snap to Road Requests - Advanced | number | e.g. `Enter number of Advanced Snap to Road Requests` |
| Snap to Road Requests - Premium | number | e.g. `Enter number of Premium Snap to Road Requests` |
| Optimize Waypoints Requests - Advanced | number | e.g. `Enter number of Advanced Optimize Waypoint Requests` |
| Optimize Waypoints Requests - Premium | number | e.g. `Enter number of Premium Optimize Waypoint Requests` |
| Isolines Calculated - Advanced | number | e.g. `Enter number of Advanced Isolines Calculated` |
| Isolines Calculated - Premium | number | e.g. `Enter number of Premium Isolines Calculated` |
| Positions written | number | e.g. `Enter number of Positions written` |
| Positions read | number | e.g. `Enter number of Positions read` |
| Devices deleted | number | e.g. `Enter number of Devices deleted` |
| Position integrity evaluated | number | e.g. `Enter number of Position integrity evaluations` |
| Positions evaluated* | number | e.g. `Enter number of Positions evaluated` |
| Geofences created, deleted or described | number | e.g. `Enter number of Geofences created, deleted or described` |
| Geofence list requests | number | e.g. `Enter number of Geofence list requests` |
| Geofence-months stored | number | e.g. `Enter number of Geofence-months stored` |
| Geofence event forecast requested | number | e.g. `Enter number of Geofence events forcasted` |
| Resource create, read, update, delete, or list requests | number | e.g. `Enter number of resource create, read, update, delete, or list requests` |
| Open Data Dynamic Maps Value | number | e.g. `Enter number of Open Data Dynamic Map tiles retrieved` |
| Reverse Geocode - Core Value | number | e.g. `Enter number of Core Reverse Geocode requests` |
| Reverse Geocode - Advanced Value | number | e.g. `Enter number of Advanced Reverse Geocode requests` |
| Reverse Geocode - Stored Value | number | e.g. `Enter number of Stored Reverse Geocode requests` |

---

## Amazon Lookout for Metrics
_Slug: `LookoutForMetrics`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Total number of measures | text | e.g. `Enter the total number of measures` |
| Total number of dimension values | text | e.g. `Enter the total number of dimension values` |

---

## Amazon Lookout for Vision
_Slug: `LookoutVision`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of plants | text |  |
| Number of production lines per plant | text |  |
| Number of inspection points per production line | text |  |
| Number of cameras per inspection point | text |  |
| Time to train initial model (hours) | text |  |
| Average number of model retrains per model per month | text |  |
| Number of inference units | text |  |
| Number of production shifts per day | text |  |
| Production hours per shift | text |  |
| Production days per month | text |  |

---

## Amazon Macie
_Slug: `Macie`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of S3 buckets | text |  |
| Total bytes in S3 storage | text |  |
| Value | number | e.g. `Enter total bytes in S3 storage` |
| Unit | dropdown |  |
| Total bytes scanned per month | text |  |
| The percentage of your objects which are compressed (such as .gz, or .tar)? | number | e.g. `Enter percentage of objects compressed` |
| Compression Ratio | dropdown |  |
| Number of objects monitored for automated data discovery | text | e.g. `Enter total number of objects in s3` |

---

## Amazon Managed Grafana
_Slug: `grafana`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of active editors/administrators | number | e.g. `Enter number of active editors/administrators` |
| Unit | dropdown |  |
| Number of active viewers | number | e.g. `Enter number of active viewers` |
| Plus Enterprise Plugin Users | dropdown |  |

---

## Amazon Managed Service for Apache Flink
_Slug: `KinesisDataAnalytics`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Apache Flink applications | text | e.g. `Enter number of applications` |
| Apache Flink KPUs | text |  |
| Value | number | e.g. `Enter number of KPUs per application` |
| Unit | dropdown |  |
| Durable application backups maintained | text | e.g. `Enter number of backups` |
| Durable application backup storage (average size) | text |  |
| Studio applications | text | e.g. `Enter number of applications` |
| Studio KPUs | text |  |

---

## Amazon Managed Service for Prometheus
_Slug: `Prometheus`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Select Metric | dropdown |  |
| Average active time series | text |  |
| Avg Collection Interval (in seconds) | text |  |
| Retention Period (in days) | text |  |
| Average Number of Dashboard users per day | text | e.g. `Users per day` |
| Number of Prometheus rules | text | e.g. `Number` |
| Average rule execution interval (in seconds) | text |  |
| Average number of queries per day per dashboard user | text | e.g. `Avg queries per day per dashboard user` |
| Average samples per query for Monitoring queries | text |  |
| Average samples per query for Alerting queries | text |  |
| Number of collectors | text | e.g. `Enter the number of collectors` |
| Number of Samples collected | number | e.g. `Enter number samples collected` |
| Unit | dropdown |  |
| Number of EC2 instances (e.g EKS nodes) | text |  |
| Prometheus metrics per EC2 instances | text |  |
| Metric collection interval (in seconds) | text |  |

---

## Amazon Managed Streaming for Apache Kafka (MSK)
_Slug: `MSK`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Kafka broker nodes | text |  |
| Storage per Broker | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Desired Provisioned Storage Throughput (MiBps) | text | e.g. `Enter the Provisioned Storage Throughput (MiBps).` |
| Number of authentication schemes configured for private connectivity | text | e.g. `Enter number of authentication schemes configured for private connectivity` |
| Data processed for private connectivity | number | e.g. `Enter data processed for private connectivity` |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Intra-Region Data Transfer | text |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |
| Average monthly ingress throughput | number | e.g. `Enter amount` |
| Average monthly egress throughput | number | e.g. `Enter amount` |
| Number of partitions (leader partition only) | text | e.g. `Enter number of partitions` |
| Data retention period | number |  |
| Number of MSK Connect Units (MCUs) | text | e.g. `Enter amount` |

---

## Amazon Managed Workflows for Apache Airflow
_Slug: `MWAA`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Select an environment | dropdown |  |
| Minimum workers | text |  |
| Maximum workers | text |  |
| Unit | dropdown |  |
| Minimum web servers | text |  |
| Maximum web servers | text |  |
| Number of schedulers | text |  |
| Data storage size | number |  |
| Hours at maximum workers Value | number | e.g. `Enter the number of management events` |
| Hours at maximum web servers Value | number | e.g. `Enter the number of management events` |

---

## Amazon MemoryDB
_Slug: `memorydb`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of nodes | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Instance Family | dropdown |  |
| Pricing model | dropdown |  |
| Nodes | text |  |
| Data Written | text |  |
| Snapshot storage | text |  |

---

## Amazon MQ
_Slug: `MQ`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Broker type | dropdown |  |
| Number of Brokers running | text | e.g. `Enter the amount` |
| Amazon MQ Broker Instance | dropdown |  |
| Broker storage type | dropdown |  |
| Storage per Broker | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Intra-Region Data Transfer | text |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |
| Amazon RabbitMQ Broker Instance | dropdown |  |

---

## Amazon Neptune
_Slug: `neptune`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Neptune Cluster Configuration Option | dropdown |  |
| Number of instances | text |  |
| Usage (Neptune instances) | number |  |
| Unit | dropdown |  |
| Pricing model | dropdown |  |
| Number of workbench instances | text |  |
| Usage (Neptune Workbench instances) | number |  |
| Data stored | text |  |
| Value | number | e.g. `Enter storage amount` |
| Number of I/O operations (Requests) | text |  |
| Backup storage | text |  |
| Neptune Serverless Configuration Option | dropdown |  |
| Number of serverless instances | text | e.g. `Enter number of instances` |
| Min NCUs per hour | text | e.g. `Enter NCU amount per hour` |
| Average hours of Idle state | text | e.g. `Enter avg hours` |
| Average NCUs used per hour when active | text | e.g. `Enter amount` |
| Neptune Product | dropdown |  |

---

## Amazon OpenSearch Service
_Slug: `OpenSearchService`_

> **Configuration prerequisite:** Click the radio button labelled **"Configure Amazon OpenSearch Serverless"** before filling any other fields — this reveals the serverless form (Indexing OCUs, Search and Query OCUs, index data size, etc.).

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Nodes | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Instance Node Type | dropdown |  |
| Pricing model | dropdown |  |
| Storage Type | dropdown |  |
| Number of instances | text | e.g. `Enter amount` |
| Storage for each Amazon OpenSearch Service instance | dropdown |  |
| Storage amount per volume (gp3) | text |  |
| Provisioning IOPS per volume (gp3) | text | e.g. `Enter amount` |
| Provisioning throughput (MB/s) per volume (gp3) | text |  |
| Managed storage amount (per UltraWarm instance) | text |  |
| Managed storage size | text |  |
| How many Indexing OCUs? | text | e.g. `Enter number of Indexing OCUs` |
| How many Search and Query OCUs? | text | e.g. `Enter number of Search and Query OCUs` |
| How big is the index data? | number | e.g. `Enter amount` |
| How many Ingestion OCUs? | text | e.g. `Enter number of Ingestion OCUs` |

---

## Amazon Personalize
_Slug: `personalize`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Average amount of data ingested per month | number |  |
| Unit | dropdown |  |
| Number of Users in dataset | text |  |
| Number of hours recommender is active per month | text |  |
| Number of additional recommendations per hour | text |  |
| Number of hours with additional recommendations per month | text |  |
| Number of recommender hours with metadata enabled per month | text |  |
| Number of additional recommendations with metadata enabled per month | text |  |
| Average training hours per month | text |  |
| Number of batch recommendations per month | text |  |
| Number of real-time recommendation requests per month | text |  |
| Number of real-time recommendation requests with metadata enabled per month | text |  |

---

## Amazon Pinpoint
_Slug: `Pinpoint`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of push notifications | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Number of in-app message requests | number | e.g. `Enter amount` |

---

## Amazon Polly
_Slug: `polly`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of requests (Standard Text-to-Speech) | number |  |
| Unit | dropdown |  |
| Number of characters per request including white spaces, but excluding SSML | text |  |

---

## Amazon Quantum Ledger Database (QLDB)
_Slug: `qldb`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Write I/Os | text |  |
| Value | number | e.g. `Enter number of Write I/Os` |
| Unit | dropdown |  |
| Number of Read I/Os | text |  |
| Journal Storage | text |  |
| Indexed Storage | text |  |

---

## Amazon QuickSight
_Slug: `QuickSight`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Readers | text | e.g. `Enter amount` |
| Number of Authors | text |  |
| Percent of Authors with an annual subscription | number |  |
| Percent of Authors paying month to month | number |  |
| SPICE capacity in gigabytes (GB) | text |  |
| Percent of active readers (twice a day) | number |  |
| Percent of frequent readers (twice a week) | number |  |
| Percent of occasional readers (twice a month) | number |  |
| Percent of inactive readers (less than monthly) | number |  |
| Number of Questions | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Number of Metrics | number | e.g. `Enter the number of metrics` |

---

## Amazon RDS Custom for Oracle
_Slug: `RDSCustomForOracle`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of RDS Custom for Oracle instances | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Database edition | dropdown |  |
| Deployment option | dropdown |  |
| Pricing model | dropdown |  |
| Storage for each RDS Custom instance | dropdown |  |
| Storage amount | number | e.g. `Enter amount` |
| Additional backup storage | number | e.g. `Enter amount` |

---

## Amazon RDS Custom for SQL Server
_Slug: `RDSCustomForSQLServer`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of RDS Custom for SQL Server instances | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Database edition | dropdown |  |
| Engine Media Type | dropdown |  |
| Deployment option | dropdown |  |
| Pricing model | dropdown |  |
| Storage for each RDS Custom for SQL Server instance | dropdown |  |
| Storage amount | number | e.g. `Enter amount` |
| Additional backup storage | number | e.g. `Enter amount` |

---

## Amazon RDS for Db2
_Slug: `RDSDb2`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Nodes | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Deployment selection | dropdown |  |
| Pricing Model | dropdown |  |
| Term | dropdown |  |
| Purchase option | dropdown |  |
| License Model | dropdown |  |
| Database edition | dropdown |  |
| Storage volume | dropdown |  |
| Storage amount | number | e.g. `Enter amount` |
| Additional backup storage | number | e.g. `Enter amount` |

---

## Amazon RDS for MariaDB
_Slug: `RDSMariaDB`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Nodes | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Deployment selection | dropdown |  |
| Pricing model | dropdown |  |
| Would you be creating an RDS Proxy with the database? | dropdown |  |
| Storage volume | dropdown |  |
| Storage amount | number | e.g. `Enter amount` |
| Would you be enabling Database Insights with the database? | dropdown |  |
| Retention period for performance insights | dropdown |  |
| Additional backup storage | number | e.g. `Enter amount` |
| Total Size of Backup Processed for Export (GB) | number |  |

---

## Amazon RDS for MySQL
_Slug: `RDSMySQL`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Nodes | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Deployment option | dropdown |  |
| Pricing model | dropdown |  |
| Would you be creating an RDS Proxy with the database? | dropdown |  |
| Storage for each RDS instance | dropdown |  |
| Storage amount | number | e.g. `Enter amount` |
| Would you be enabling Database Insights with the database? | dropdown |  |
| Retention period for performance insights | dropdown |  |
| Do you plan on running an Extended Support major version (e.g. MySQL 5.7 or higher)? | dropdown |  |
| Please choose the pricing year for RDS Extended Support (Pricing in year 3 is higher than the pricing in the first 2 years) | dropdown |  |
| Number of hours running on Amazon RDS Extended Support | number |  |
| Additional backup storage | number | e.g. `Enter amount` |
| Total Size of Backup Processed for Export (GB) | number |  |

---

## Amazon RDS for Oracle
_Slug: `amazonRDSOracle`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Nodes | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Deployment option | dropdown |  |
| Pricing model | dropdown |  |
| License | dropdown |  |
| Database edition | dropdown |  |
| Storage for each RDS instance | dropdown |  |
| Storage amount | number | e.g. `Enter amount` |
| Would you be enabling Database Insights with the database? | dropdown |  |
| Retention period for performance insights | dropdown |  |
| Additional backup storage | number | e.g. `Enter amount` |

---

## Amazon RDS for PostgreSQL
_Slug: `RDSPostgreSQL`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Nodes | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Deployment Option | dropdown |  |
| Pricing Model | dropdown |  |
| Would you be creating an RDS Proxy with the database? | dropdown |  |
| Storage volume | dropdown |  |
| Storage amount | number | e.g. `Enter amount` |
| Would you be enabling Database Insights with the database? | dropdown |  |
| Retention period for performance insights | dropdown |  |
| Do you plan on running an Extended Support major version (PostgreSQL 11 or higher)? | dropdown |  |
| Please choose the pricing year for RDS Extended Support (Pricing in year 3 is higher than the pricing in the first 2 years) | dropdown |  |
| Number of hours running on Amazon RDS Extended Support | number |  |
| Additional backup storage | number | e.g. `Enter amount` |
| Total Size of Backup Processed for Export (GB) | number |  |

---

## Amazon RDS for SQL server
_Slug: `RDSSQLServer`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Nodes | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Pricing model | dropdown |  |
| Deployment option | dropdown |  |
| License | dropdown |  |
| Database edition | dropdown |  |
| Unbundled Licensing | dropdown |  |
| Optimize CPU | dropdown |  |
| Would you be creating an RDS Proxy with the database? | dropdown |  |
| Storage for each RDS instance | dropdown |  |
| Storage amount | number | e.g. `Enter amount` |
| Would you be enabling Database Insights with the database? | dropdown |  |
| Retention period for performance insights | dropdown |  |
| Additional backup storage | number | e.g. `Enter amount` |

---

## Amazon RDS on AWS Outposts
_Slug: `RDSOutposts`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of RDS for Outposts instances | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Database Engine | dropdown |  |
| Deployment option | dropdown |  |
| Additional backup storage | number | e.g. `Enter amount` |

---

## Amazon Redshift
_Slug: `Redshift`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Nodes | text |  |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Pricing model | dropdown |  |
| Additional backup storage | number | e.g. `Enter amount` |
| Data scanned | number | e.g. `Enter amount` |
| Managed storage size | text |  |
| Data Transfer In To | number | e.g. `Enter amount` |
| Workload size | dropdown |  |
| Base RPU | dropdown |  |
| Expected daily runtime (hours) | text | e.g. `Enter number of hours` |

---

## Amazon Rekognition
_Slug: `amazon_rekognition`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of images processed with labels API calls per month | number | e.g. `Enter the amount` |
| Unit | dropdown |  |
| Number of images processed with content moderation API calls per month | number | e.g. `Enter the amount` |
| Number of images processed with detect text API calls per month | number | e.g. `Enter the amount` |
| Number of images processed with celebrity API calls per month | number | e.g. `Enter the amount` |
| Number of images processed with PPE detection API calls per month | number | e.g. `Enter the amount` |
| Number of images processed with Image Properties API calls per month | number | e.g. `Enter the amount` |
| Number of DetectFaces API calls per month | text |  |
| Value | number | e.g. `Enter the amount` |
| Number of CompareFaces API calls per month | text |  |
| Number of IndexFaces API calls per month | text |  |
| Number of AssociateFaces API calls per month | text |  |
| Number of SearchUsers API calls per month | text |  |
| Number of SearchUsersByImage API calls per month | text |  |
| Number of SearchFaces API calls per month | text |  |
| Number of SearchFacesByImage API calls per month | text |  |
| Number of faces stored in a collection | text |  |
| Number of users stored in a collection | text |  |
| Minutes of video processed with label detection API per month | text | e.g. `Enter the amount` |
| Minutes of video processed with content moderation API per month | text | e.g. `Enter the amount` |
| Minutes of video processed with text detection API per month | text | e.g. `Enter the amount` |
| Minutes of video processed with face detection API per month | text | e.g. `Enter the amount` |
| Minutes of video processed with celebrity recognition API per month | text | e.g. `Enter the amount` |
| Minutes of video processed with face search API per month | text | e.g. `Enter the amount` |
| Minutes of video processed with person pathing API per month | text | e.g. `Enter the amount` |
| Minutes of video processed with shot detection API per month | text | e.g. `Enter the amount` |
| Minutes of video processed with technical cues detection API per month | text | e.g. `Enter the amount` |
| Minutes of streaming video processed with label detection API per month | text | e.g. `Enter the amount` |
| Estimate based on | dropdown |  |
| Number of model training hours (one-time) | text |  |
| Number of inference hours per day | text |  |
| Number of inference units | text |  |
| Inference processed for number of days per month | text |  |
| Number of face liveness checks per month | text | e.g. `Enter the amount` |

---

## Amazon Route 53
_Slug: `Route53`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Hosted Zones | text | e.g. `Enter the amount` |
| Traffic Flow | text | e.g. `Enter the amount` |
| Standard queries | number | e.g. `Enter query count` |
| Unit | dropdown |  |
| Latency based routing queries | number | e.g. `Enter query amount` |
| Geo DNS queries | number | e.g. `Enter query amount` |
| IP-based routing queries | number | e.g. `Enter query amount` |
| IP (CIDR) blocks | text | e.g. `Enter the amount` |
| Basic Checks Within AWS | text | e.g. `Enter the amount` |
| Basic Checks Outside of AWS | text | e.g. `Enter the amount` |
| HTTPS Checks Within AWS | text | e.g. `Enter the amount` |
| HTTPS Checks Outside of AWS | text | e.g. `Enter the amount` |
| String Matching Checks Within AWS | text | e.g. `Enter the amount` |
| String Matching Checks Outside of AWS | text | e.g. `Enter the amount` |
| Fast Interval Checks Within AWS | text | e.g. `Enter the amount` |
| Fast Interval Checks Outside of AWS | text | e.g. `Enter the amount` |
| Latency Measurement Checks Within AWS | text | e.g. `Enter the amount` |
| Latency Measurement Checks Outside of AWS | text | e.g. `Enter the amount` |
| Number of Elastic Network Interfaces | text | e.g. `Enter the amount` |
| Recursive average DNS queries | number | e.g. `Enter query count` |
| Number of domains stored | text | e.g. `Enter the amount` |
| DNS queries | number | e.g. `Enter query count` |
| Number of VPCs associated to the rule group | text | e.g. `Enter the amount` |
| Number of hours the rule group is associated for | number | e.g. `Enter number of hours` |
| Additional Records in Hosted Zones Enter the sum of RRsets records in excess of 10K in each zone. | text | e.g. `Enter the sum of RRsets records in excess of 10K in each zone.` |

---

## Amazon SageMaker
_Slug: `amazon_sagemaker`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of data scientist(s) | text | e.g. `Enter the number of data scientist(s) per month` |
| Number of Studio Notebook instances per data scientist | text | e.g. `Enter the number of Studio Notebook instances per data scientist per month` |
| Studio Notebook hour(s) per day | text | e.g. `Enter the number of hours Studio Notebooks are used per day` |
| Studio Notebook day(s) per month | text | e.g. `Enter the number of days Studio Notebooks are used per month` |
| Number of data scientist(s)/ ML engineer(s) | text | e.g. `Enter the number of data scientist(s) per month` |
| Number of Code editor private spaces per data scientist/ ML engineer | text | e.g. `Enter the number of Code editor private spaces per data scientist/ ML engineer per month` |
| Number of Code Editor IDE usage hours per day | text | e.g. `Enter the number of Code Editor IDE usage hours per day` |
| Code Editor day(s) per month | text | e.g. `Enter the number of days Code Editot IDE are used per month` |
| Number of RStudio Session instances per data scientist | text | e.g. `Enter the number of RStudio Session instances per data scientist per month` |
| RStudio Session hour(s) per day | text | e.g. `Enter the number of hours RStudio Session are used per day` |
| RStudio Session day(s) per month | text | e.g. `Enter the number of days RStudio Session are used per month` |
| Number of On-Demand Notebook instances per data scientist | text | e.g. `Enter the number of On-Demand Notebook instances per data scientist per month` |
| On-Demand Notebook hour(s) per day | text | e.g. `Enter the number of hours On-Demand Notebook is used per day` |
| On-Demand Notebook day(s) per month | text | e.g. `Enter the number of days On-Demand Notebook is used per month` |
| Add Elastic Inference Accelerator instances | dropdown |  |
| Elastic Inference Instance | dropdown |  |
| Storage | dropdown |  |
| Value | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Number of processing jobs per month | text | e.g. `Enter the number of processing jobs per month` |
| Number of instances per job | text | e.g. `Enter the number of instances per job` |
| Hour(s) per instance per job | text | e.g. `Enter the number of hours per instance per job` |
| Data Wrangler hour(s) per day | text | e.g. `Enter the number of hours Data Wrangler instances are used per day` |
| Data Wrangler day(s) per month | text | e.g. `Enter the number of days Data Wrangler instances are used per month` |
| Number of data wrangler jobs per month | text | e.g. `Enter the number of data wrangler jobs per month` |
| Data storage size | number | e.g. `Enter storage amount` |
| Average record size | number | e.g. `Enter Average record size` |
| Number of writes | number | e.g. `Enter the number of writes` |
| Number of reads | number | e.g. `Enter the number of reads` |
| Write rate | number | e.g. `Enter the write rate` |
| Read rate | number | e.g. `Enter the read rate` |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |
| Number of training jobs per month | text | e.g. `Enter the number of training jobs per month` |
| Number of models deployed | text | e.g. `Enter the number of models deployed` |
| Number of models per endpoint | text | e.g. `Enter the number of models per endpoint` |
| Number of instances per endpoint | text | e.g. `Enter the number of instances per endpoint` |
| Endpoint hour(s) per day | text | e.g. `Enter the number of hours endpoint is active per day` |
| Endpoint day(s) per month | text | e.g. `Enter the number of days endpoint is active per month` |
| Number of Model Monitor jobs per month | text | e.g. `Enter the number of Model Monitor jobs per month` |
| Number of Model Monitor instances per job | text | e.g. `Enter the number of Model Monitor instances per job` |
| Hour(s) per Model Monitor instance per job | text | e.g. `Enter the number of hours per Model Monitor instance per job` |
| Data Processed IN | number | e.g. `Enter Data Processed IN` |
| Data Processed OUT | number | e.g. `Enter Data Processed OUT` |
| Number of Batch Transform jobs per month | text | e.g. `Enter the number of Batch Transform jobs per month` |
| Number of registered devices | text | e.g. `Enter number of registered devices` |
| Number of managed models | text | e.g. `Enter number of managed models per month` |
| Requests units | dropdown |  |
| Number of request per month | text | e.g. `Enter number of requests in units selected` |
| Duration of each request (ms) | text | e.g. `Enter the duration of each request (ms)` |
| Memory (MB) | dropdown |  |
| Time for which Provisioned Concurrency is enabled | text |  |
| Number of requests for Provisioned Concurrency per month | text | e.g. `Enter number of requests in units selected` |
| Number of Autopilot Jobs per month | text | e.g. `Enter Number of Autopilot Jobs per month` |
| Number of training hours per Autopilot job | text | e.g. `Enter Number of training hours per autopilot job` |
| Small tracking servers | text |  |
| Medium tracking servers | text |  |
| Large tracking servers | text |  |
| Hours of operation | text |  |
| Days of operation | text |  |
| Provisioned Concurrency value Enter number of requests in units selected | text | e.g. `Enter number of requests in units selected` |

---

## Amazon SageMaker Ground Truth
_Slug: `SageMakerGroundTruth`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Dataset object type | dropdown |  |
| Number of dataset objects | number | e.g. `Enter a number` |
| Unit | dropdown |  |
| Number of workers per dataset object | text | e.g. `Enter number of workers` |
| Number of human tasks per month | text | e.g. `Enter number of human tasks per month` |

---

## Amazon Security Lake
_Slug: `amazonSecurityLake`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| CloudTrail events | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Other AWS Logs | text |  |

---

## Amazon Simple Email Service (SES)
_Slug: `SES`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Open Ingress Endpoint(s) | number | e.g. `Enter number of endpoints` |
| Unit | dropdown |  |
| Number of Emails processed by Mail Manager | number | e.g. `Enter number of emails` |
| Email messages sent from EC2 | number | e.g. `Enter amount` |
| Attachment data sent from EC2 | number | e.g. `Enter size of attachments` |
| Email messages sent from email client | number | e.g. `Enter amount` |
| Attachment data sent from email client | number | e.g. `Enter size of attachments` |
| Email messages received | number | e.g. `Enter amount` |
| Average size of email processed by Mail Manager | number | e.g. `Enter size` |
| Email message sent via dedicated IPs (managed) | number | e.g. `Enter amount` |
| Number of dedicated IP(standard) addresses | text | e.g. `Enter amount` |
| Virtual Delivery Manager | dropdown |  |
| Gigabytes Inserted & Indexed | number | e.g. `Enter amount` |
| Gigabytes Already Stored | number | e.g. `Enter amount` |

---

## Amazon Simple Notification Service (SNS)
_Slug: `SNS`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Requests | number | e.g. `Enter the amount` |
| Unit | dropdown |  |
| HTTP/HTTPS Notifications | number | e.g. `Enter the amount` |
| EMAIL/EMAIL-JSON Notifications | number | e.g. `Enter the amount` |
| SQS Notifications | number | e.g. `Enter the amount` |
| Amazon Web Services Lambda | number | e.g. `Enter the amount` |
| Amazon Kinesis Data Firehose | number | e.g. `Enter the amount` |
| Mobile Push Notifications | number | e.g. `Enter the amount` |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |
| Publish and Delivery Message Scanning | text |  |
| Value | number | e.g. `Enter amount` |
| Audit Reporting | text |  |
| The amount of outbound payload data scanned per month | number | e.g. `Enter amount of outbound payload data scanned per month` |
| Average message size | number | e.g. `Enter average message size` |
| Number of subscriptions | text | e.g. `Enter Number of subscriptions per month` |
| Retention Period | number | e.g. `Enter retention period` |

---

## Amazon Simple Queue Service (SQS)
_Slug: `SQS`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Standard queue requests | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| FIFO queue requests | number | e.g. `Enter amount` |
| Fair queue requests | number | e.g. `Enter amount` |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |

---

## Amazon Simple Storage Service (S3)
_Slug: `S3`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| S3 Standard storage | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| How will data be moved into S3 Standard? | dropdown |  |
| PUT, COPY, POST, LIST requests to S3 Standard | text | e.g. `Enter amount of requests` |
| GET, SELECT, and all other requests from S3 Standard | text | e.g. `Enter amount of requests` |
| Data returned by S3 Select | text |  |
| Value | number | e.g. `Enter amount` |
| Data scanned by S3 Select | text |  |
| S3 INT storage | number | e.g. `Enter amount` |
| S3 INT Average Object Size | text |  |
| How will data be moved into S3 INT? | dropdown |  |
| Percentage of Storage in INT-Frequent Access Tier | number |  |
| Percentage of Storage in INT-Infrequent Access Tier (% of storage that hasn't been accessed in the last 30 days) | number |  |
| Percentage of Storage in INT-Archive Instant Access Tier (% of storage that hasn't been accessed in the last 90 days) | number |  |
| Percentage of Storage in INT-Archive Access Tier (% of storage that hasn't been accessed for a minimum of 90 days) | number |  |
| Percentage of Storage in INT-Deep Archive Access Tier (% of storage that hasn't been accessed for a minimum of 180 days) | number |  |
| PUT, COPY, POST, LIST requests to S3 INT | text | e.g. `Enter amount of requests` |
| GET, SELECT, and all other requests from S3 INT | text | e.g. `Enter amount of requests` |
| Lifecycle Transition requests | text | e.g. `Enter amount of requests` |
| S3 Standard-IA storage | number | e.g. `Enter amount` |
| How will data be moved into S3 Standard-IA ? | dropdown |  |
| PUT, COPY, POST, LIST requests to S3 Standard-IA | text | e.g. `Enter amount of requests` |
| GET, SELECT, and all other requests from S3 Standard-IA | text | e.g. `Enter amount of requests` |
| Data retrievals | text |  |
| S3 Glacier Flexible Retrieval storage | number | e.g. `Enter amount` |
| S3 Glacier Flexible Retrieval Average Object Size | text |  |
| How will data be moved into S3 Glacier Flexible Retrieval? | dropdown |  |
| PUT, COPY, POST, LIST requests to S3 Glacier Flexible Retrieval | text | e.g. `Enter amount of requests` |
| Lifecycle Transitions into S3 Glacier Flexible Retrieval | text | e.g. `Enter amount of requests` |
| Restore requests (Standard) | text | e.g. `Enter amount of requests` |
| Restore requests (Expedited) | text | e.g. `Enter amount of requests` |
| Restore requests (Bulk) | text | e.g. `Enter amount of requests` |
| Provisioned Capacity Units | dropdown |  |
| S3 Glacier Deep Archive storage | number | e.g. `Enter amount` |
| S3 Glacier Deep Archive Average Object Size | text |  |
| How will data be moved into S3 Glacier Deep Archive? | dropdown |  |
| PUT, COPY, POST, LIST requests to S3 Glacier Deep Archive | text | e.g. `Enter amount of requests` |
| Lifecycle Transitions into S3 Glacier Deep Archive | text | e.g. `Enter amount of requests` |
| S3 Storage Lens Objects | number | e.g. `Enter a number` |
| S3 Batch Operations Jobs | number | e.g. `Enter a number` |
| S3 Batch Operations Objects | number | e.g. `Enter a number` |
| Size of encrypted data | number | e.g. `Enter amount` |
| S3 General Purpose Buckets | number | e.g. `Enter a number` |
| S3 Inventory | number | e.g. `Enter a number` |
| S3 Storage Class Analysis | number | e.g. `Enter a number` |
| S3 Object Tagging | number | e.g. `Enter a number` |
| S3 One Zone-IA storage | number | e.g. `Enter amount` |
| How will data be moved into S3 One Zone-IA? | dropdown |  |
| PUT, COPY, POST, LIST requests to S3 One Zone-IA | text | e.g. `Enter amount of requests` |
| GET, SELECT, and all other requests from S3 One Zone-IA | text | e.g. `Enter amount of requests` |
| Number of indexes | text | e.g. `Enter number of indexes` |
| Number of vectors per index | text | e.g. `Enter Number of vectors per index` |
| Vector Dimensions | text | e.g. `Enter number` |
| Filterable metadata (KB) per vector | text |  |
| Non-filterable metadata (KB) per vector | text |  |
| Key size (KB) per vector | text |  |
| Percentage of vectors overwritten per month | number | e.g. `Field value` |
| Total number of queries per month (across all indexes) | number | e.g. `Enter amount` |
| GET requests from S3 | text | e.g. `Enter number of requests` |
| Duration that the Lambda function is set to execute per request (in ms) | text | e.g. `Enter duration in ms` |
| Amount of memory allocated to the Lambda function | text |  |
| Size of data returned by S3 Object Lambda | text |  |
| S3 Glacier Instant Retrieval storage | number | e.g. `Enter amount` |
| How will data be moved into S3 Glacier Instant Retrieval? | dropdown |  |
| PUT, COPY, POST, LIST requests to S3 Glacier Instant Retrieval | text | e.g. `Enter amount of requests` |
| GET, SELECT, and all other requests from S3 Glacier Instant Retrieval | text | e.g. `Enter amount of requests` |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |
| S3 Express One Zone storage | number | e.g. `Enter amount` |
| PUT, COPY, POST, LIST, RENAME requests to S3 Express One Zone | text | e.g. `Enter amount of requests` |
| GET and all other requests from S3 Express One Zone | text | e.g. `Enter amount of requests` |
| PUT/ COPY request size | number | e.g. `Enter average PUT/ COPY request size` |
| GET request size | number | e.g. `Enter average GET request size.` |
| Number of AccessGrants Requests | text | e.g. `Enter number of requests` |
| Your S3 bucket (or prefix) size | text |  |
| % of bucket read (total read throughput) | number | e.g. `e.g., 5` |
| % objects read smaller than 128 KiB | number | e.g. `e.g., 10` |
| Total Write Throughput in month | text |  |

---

## Amazon Simple Workflow Service (SWF)
_Slug: `SWF`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Workflow Executions | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Total Tasks, Markers, Timers and Signals | text | e.g. `Enter number of users` |
| Workflow lifetime | number | e.g. `Enter amount` |
| Workflow retention | number | e.g. `Enter amount` |

---

## Amazon Textract
_Slug: `Textract`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of pages | text | e.g. `Enter amount` |
| Percent of pages with text (Detect Document Text API) | number | e.g. `Enter %` |
| Percent of pages with Queries (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Tables (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Tables and Queries (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Forms (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Forms and Queries (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Forms and Tables (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Tables, Forms and Queries (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Layouts (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Layout and Forms (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Layout and Tables (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Layout and Queries (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Layout, Forms and Tables (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Layout, Tables and Queries (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Layout, Forms and Queries (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Layout, Forms, Tables and Queries (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with invoices and receipts (Analyze Expense API) | number | e.g. `Enter %` |
| Percent of pages with identity documents (Analyze ID API) | number | e.g. `Enter %` |
| Percent of pages with lending documents (Analyze Lending API) | number | e.g. `Enter %` |
| Percent of pages with signatures (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Custom Queries (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Custom Queries and Pretrained Tables (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Custom Queries and Pretrained Forms (Analyze Document API) | number | e.g. `Enter %` |
| Percent of pages with Custom Queries and Pretrained Forms and Pretrained Tables (Analyze Document API) | number | e.g. `Enter %` |

---

## Amazon Timestream
_Slug: `AmazonTimestream`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| InfluxDB Product | dropdown |  |
| Version | dropdown |  |
| Deployment Option | dropdown |  |
| Instance Type | dropdown |  |
| Pricing Model | dropdown |  |
| Volume Type | dropdown |  |
| Estimated Monthly Storage | number | e.g. `Enter storage` |
| Unit | dropdown |  |

---

## Amazon Transcribe
_Slug: `Transcribe`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Total number of minutes processed in batch by standard Amazon Transcribe | number |  |
| Unit | dropdown |  |
| How many minutes out of the total batch minutes will use Content/PII Redaction? | number |  |
| Total number of streaming minutes processed by standard Amazon Transcribe | number |  |
| How many minutes out of the total streaming minutes will use Content/PII Redaction? | number |  |

---

## Amazon Transcribe Medical
_Slug: `TranscribeMedical`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of minutes of medical audio transcription per month | number |  |
| Unit | dropdown |  |

---

## Amazon Translate
_Slug: `amazon_translate`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of characters including white spaces and punctuations (Standard Real-Time Translation) | text | e.g. `Enter average number of characters to be translated per month` |
| Number of characters including white spaces and punctuations (Standard Batch Translation) | text | e.g. `Enter average number of characters to be translated per month` |
| Number of characters including white spaces and punctuations (Real-Time Document Translation) | text |  |
| Value | number | e.g. `Enter average number of characters to be translated per month` |
| Unit | dropdown |  |
| Document Type | dropdown |  |

---

## Amazon Verified Permissions
_Slug: `amazonVerifiedPermissions`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Single Authorization Requests | number |  |
| Unit | dropdown |  |
| Number of Batch Authorization Requests | number |  |
| Number of Policy Management Requests | number |  |

---

## Amazon Virtual Private Cloud (VPC)
_Slug: `VPC`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Site-to-Site VPN Connections | text | e.g. `Enter the amount` |
| Average duration for each connection | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Number of subnet associations | text | e.g. `Enter the amount` |
| Number of active Client VPN connections (or users) | text |  |
| Value | number | e.g. `Enter amount` |
| Working days per month | text | e.g. `Enter the number of working days` |
| Number of network assessments per month | text | e.g. `Enter the number of network assessments using Network Access Analyzer in a month.` |
| Number of ENIs (elastic network interfaces) | text | e.g. `Enter the number of EINs (elastic network interfaces).` |
| Number of connectivity analysis per month | text | e.g. `Enter the number of times you analyze connectivity.` |
| Number of traffic mirroring sessions | text | e.g. `Enter the number of traffic mirroring sessions on ENIs.` |
| Number of In-use public IPv4 addresses | text | e.g. `Enter the number of public IPv4 addresses attached to EC2 instances and AWS services.` |
| Number of Idle public IPv4 addresses | text | e.g. `Enter the number of Idle public IPv4 addresses allocated to the account, unattached to AWS services.` |
| Number of active IP addresses | text | e.g. `Enter the number of IP addresses used on EC2 instance.` |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Intra-Region Data Transfer | text |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |
| Number of Route Server endpoints | text | e.g. `Enter the number of of Route Server endpoints.` |
| Number of NAT Gateways | text | e.g. `Enter the amount` |
| Data Processed per NAT Gateway | number | e.g. `Enter amount` |
| Number of Regional NAT Gateways | text | e.g. `Enter the amount` |
| Number of Availability Zones Regional NAT Gateways is active in | text | e.g. `Enter number of AZs` |
| Data processed per Regional NAT Gateway | text |  |
| Number of Transit Gateway attachments | text | e.g. `Enter the amount` |
| Ingress data processed per TGW attachment | number | e.g. `Enter amount` |
| Number of Multicast Receivers | text | e.g. `Enter the amount` |
| Multicast data processed per Transit Gateway Receiver | number | e.g. `Enter amount` |
| Number of VPC Interface endpoints per AWS region | text | e.g. `Enter the amount` |
| Number of Availability Zones an Interface endpoint is deployed in | text | e.g. `Enter the amount` |
| Total data processed by all VPCE Interface endpoints in the AWS region | text |  |
| Number of Availability Zones that Gateway Load Balancer is deployed to | text |  |
| Total processed bytes | text |  |
| Average number of new connections/flows | number | e.g. `Enter amount` |
| Average connection/flow duration | text |  |
| Number of Gateway Load Balancer Endpoints | text |  |
| Number of Attachments | text | e.g. `Enter the amount` |
| Number of Transit Gateway Peering Connections | text | e.g. `Enter the amount` |
| Total amount of data processed | number | e.g. `Enter amount` |

---

## Amazon WorkSpaces
_Slug: `WorkSpaces`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of WorkSpaces | text |  |
| Operating system | dropdown |  |
| License | dropdown |  |
| Bundle type | dropdown |  |
| Root volume | dropdown |  |
| User volume | dropdown |  |
| Billing option | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Additional storage | text |  |
| Plus Application Bundle | dropdown |  |
| Fleet type | dropdown |  |
| Days in week | text |  |
| Peak duration (hours) per day | text | e.g. ` ` |
| Average off-peak concurrent users per hour | text |  |
| Average peak concurrent users per hour | text |  |
| Days in weekend | text |  |

---

## Amazon WorkSpaces Applications
_Slug: `amazonAppStream`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Fleet type | dropdown |  |
| Operating system | dropdown |  |
| Multi Session Required? | dropdown |  |
| License model | dropdown |  |
| Number of users per month | text |  |
| Number of working hours per day | text |  |
| Buffer capacity as % of concurrency | number |  |
| Do you need License included Applications? | dropdown |  |
| Instance Disk Volume size | text |  |
| Days in week | text |  |
| Peak duration (hours) per day | text | e.g. ` ` |
| Average off-peak concurrent users per hour | text |  |
| Average peak concurrent users per hour | text |  |
| Days in weekend | text |  |

---

## AWS Amplify
_Slug: `Amplify`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Select build instance size | dropdown |  |
| Number of build minutes | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Data stored per month | number | e.g. `Enter amount` |
| Data served per month | number | e.g. `Enter amount` |
| Number of SSR requests | number | e.g. `Enter amount` |
| Duration of each request (in ms) | text | e.g. `Enter duration in ms` |
| Do you want to enable Web Application Firewall? | dropdown |  |

---

## AWS App Runner
_Slug: `apprunner`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Container compute size | dropdown |  |
| Container memory size | dropdown |  |
| Concurrency | text | e.g. `Enter the number of requests per second` |
| Minimum provisioned container instances | text |  |
| Peak traffic hours | text | e.g. `Enter number of hours per day` |
| Number of requests during peak traffic (requests/second) | text | e.g. `Enter number of requests received per second` |
| Number of requests during off-peak traffic (requests/second) | text | e.g. `Enter number of requests received per second` |
| Auto deployment | dropdown |  |
| Build on App Runner | dropdown |  |
| Code deployments per month | text | e.g. `Enter number of code deployments per month` |
| Average build time (minutes) | text | e.g. `Enter average build time for your application` |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Intra-Region Data Transfer | text |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |

---

## AWS Application Migration Service
_Slug: `appmigrationsvc`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of server/s | text | e.g. `Number` |
| Number of hour/s per server | text | e.g. `Number` |

---

## AWS AppSync
_Slug: `appSync`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of API Requests | number | e.g. `Enter the number of request` |
| Unit | dropdown |  |
| Number Of Subscribed Clients | text |  |
| Average Active Duration per Subscribed Clients | number |  |
| Number of Inbound Messages (i.e. GraphQL Mutations) | number |  |
| Number of Outbound Messages | number |  |
| Cache memory size (GB) | dropdown |  |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Intra-Region Data Transfer | text |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |
| Number of connected clients | text | e.g. `Enter the number of connected clients` |
| Inbound messages published from backend | number | e.g. `Enter the number of Inbound messages published from backend` |
| Inbound messages published per client | number | e.g. `Enter the number of Inbound messages published per client` |
| Oubound messages received per client | number | e.g. `Enter the number of Oubound messages received per client` |
| Connection requests per client | number | e.g. `Enter the number of Connection requests per client` |
| Subscription requests per client | number | e.g. `Enter the number of Subscription requests per client` |
| Unsubscribe requests per client | number | e.g. `Enter the number of Unsubscribe requests per client` |
| Event handler invocations | number | e.g. `Enter the number of Event handler invocations` |
| Connection minutes per client | number | e.g. `Enter the number of Connection minutes per client` |

---

## AWS Audit Manager
_Slug: `awsAuditManager`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of accounts | text |  |
| Resource type | dropdown |  |
| Number of resources per account | text |  |
| Number of configuration snapshots (API calls) | number |  |
| Unit | dropdown |  |
| Number of configuration changes/user activity logs (Cloudtrail) | number |  |
| Number of compliance checks (Security Hub, Config) | number |  |

---

## AWS B2B Data Interchange
_Slug: `b2b-data-interchange`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of partnerships | text |  |
| Number of transformation steps per month | text |  |

---

## AWS Backup
_Slug: `Backup`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Amount of primary data to be backed up | text |  |
| Value | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Estimated annual increase in primary data (%) | number |  |
| Estimated daily change of primary data (%) | number |  |
| Hourly backups warm retention period | text |  |
| Daily backups warm retention period | text |  |
| Weekly backups warm retention period | text |  |
| Monthly backups warm retention period | text |  |
| Hourly backups cold retention period | text |  |
| Daily backups cold retention period | text |  |
| Weekly backups cold retention period | text |  |
| Monthly backups cold retention period | text |  |
| Continuous backups warm retention period | text |  |

---

## AWS Certificate Manager
_Slug: `CertificateManager`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of fully qualified domain names (FQDNs) | text | e.g. `Enter amount` |
| Number of wildcard domain names | text | e.g. `Enter amount` |
| Number of API calls | number | e.g. `Enter a number` |
| Unit | dropdown |  |

---

## AWS Cloud Map
_Slug: `CloudMap`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Registered via ECS | dropdown |  |
| Number of services to discover | text | e.g. `Enter the amount` |
| Number of API calls per service | number | e.g. `Enter the amount` |
| Unit | dropdown |  |
| Number of DNS namespaces (Route53 hosted zones) | text | e.g. `Enter the amount` |
| Number of DNS queries per registered service | number | e.g. `Enter the amount` |

---

## AWS CloudFormation
_Slug: `CloudFormation`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of third-party extensions managed | text |  |
| Total number of operations per extension | text |  |
| Value | number | e.g. `Enter number of operations per extension` |
| Unit | dropdown |  |
| Average duration per operation | text |  |

---

## AWS CloudHSM
_Slug: `CloudHSM`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Total number of hsm1.medium HSMs | text | e.g. `Enter amount` |
| Total number of hsm2m.medium HSMs | text | e.g. `Enter amount` |

---

## AWS CloudTrail
_Slug: `CloudTrail`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Management events units | dropdown |  |
| Number of management events | text |  |
| Value | number | e.g. `Enter number of management events in units selected` |
| Unit | dropdown |  |
| Management event trails | text |  |
| Read management events | text |  |
| Read management trails | text |  |
| Data events units | dropdown |  |
| S3 operations | text |  |
| S3 trails | text |  |
| Lambda data events | text |  |
| Lambda trails | text |  |
| Network activity events units | dropdown |  |
| Number of network activity events | text |  |
| Network activity event trails | text |  |
| Insight events units | dropdown |  |
| Total number of management API calls (both read and write) to be analyzed for unusual activity | text |  |
| Number of trails and/or event data stores where Insights events are enabled | text |  |
| Data ingested - CloudTrail | text |  |
| Data ingested - Other | text |  |
| Data Retention - One-year extendable retention pricing | text |  |
| Data ingested - 7 year retention | number | e.g. `Enter amount` |
| Data scanned using queries | number | e.g. `Enter amount` |

---

## AWS CodeArtifact
_Slug: `CodeArtifact`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Size of artifacts stored | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Number of API requests | number | e.g. `Enter the number of request` |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Intra-Region Data Transfer | text |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |

---

## AWS CodeBuild
_Slug: `codebuild`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| AWS CodeBuild Compute Type | dropdown |  |
| Number of builds in a month | text |  |
| Average build duration (minutes) | number |  |
| Unit | dropdown |  |
| Operating system | dropdown |  |

---

## AWS CodeDeploy
_Slug: `CodeDeploy`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of on-premise instances | text |  |
| Number of deployments | number | e.g. `Enter number of code deployments` |
| Unit | dropdown |  |

---

## AWS CodePipeline
_Slug: `CodePipeline`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of active pipelines of type V1 used per account per month | text |  |
| Number of action execution minutes used in pipeline of type V2 per account per month | text |  |

---

## AWS Config
_Slug: `Config`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Continuous Configuration items recorded | text | e.g. `Enter amount` |
| Number of Periodic Configuration items recorded | text | e.g. `Enter amount` |
| Number of Config rule evaluations | text | e.g. `Enter amount` |
| Number of Conformance pack evaluations | text | e.g. `Enter amount` |

---

## AWS Data Transfer
_Slug: `DataTransfer`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Intra-Region Data Transfer | text |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |

---

## AWS Database Migration Service
_Slug: `DMS`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of instances | text |  |
| Deployment option | dropdown |  |
| Pricing model | dropdown |  |
| Storage for each database migration instance | dropdown |  |
| Storage amount (multiple AZ) | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Number of DMS Capacity Units (DCUs) | dropdown |  |
| Availability Zone | dropdown |  |
| Expected migration runtime hours (monthly) | text | e.g. `Enter number of hours` |

---

## AWS DataSync
_Slug: `DataSync`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Choose a DataSync Task Mode | dropdown |  |
| Total data copied by AWS DataSync per month | number | e.g. `Enter amount` |
| Unit | dropdown |  |

---

## AWS Deadline Cloud
_Slug: `AWS-Deadline-cloud`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Instance | text |  |
| Operating System | dropdown |  |
| Monthly utilization | number | e.g. `Enter number` |
| Unit | dropdown |  |
| Storage per worker | number | e.g. `Enter amount` |
| Utilization (On-Demand only) | text |  |
| Value | number |  |
| Number of workers active in your fleet | text | e.g. `Enter amount` |
| Utilization | number | e.g. `Enter a number` |
| License Product | dropdown |  |
| Data processed (GB) | text |  |

---

## AWS Direct Connect
_Slug: `DirectConnect`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of ports | text |  |
| Location | dropdown |  |
| Port type | dropdown |  |
| Port capacity | dropdown |  |
| Hours used | number | e.g. `Enter number` |
| Unit | dropdown |  |
| Data transfer out | number | e.g. `Enter amount` |
| Data transfer in (free) | number | e.g. `Enter amount` |

---

## AWS Directory Service
_Slug: `DirectoryService`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Total number of directories | text |  |
| Number of total additional domain controllers | text |  |
| Edition | dropdown |  |
| Number of directories to be shared | text |  |
| Number of additional accounts to which each directory is shared | text |  |
| AD Connector size | dropdown |  |

---

## AWS Elastic Disaster Recovery
_Slug: `aws_elastic_disaster_recovery`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of source servers replicated per month | text | e.g. `Number of source servers servers replicated per month` |
| Number of disks | text | e.g. `Number of disks` |
| Average change rate on disks per day | number |  |
| Storage on all disks and all servers | text |  |
| Value | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| EBS volume type | dropdown |  |
| Cost type | dropdown |  |
| Percentage of source disks equal or larger than 125 GB | number |  |
| Number of days selected for EBS snapshot retention period | text | e.g. `Number of days selected for EBS snapshot retention period` |

---

## AWS Elemental Media Tailor
_Slug: `ElementalMediaTailor`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Basic tier channel hours per month | text |  |
| Standard tier channel hours per month | text |  |

---

## AWS Elemental MediaConnect
_Slug: `ElementalMediaConnect`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of running flows | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Flow utilization | number | e.g. `Enter number` |
| Number of outputs per flow | number | e.g. `Enter amount` |
| Bitrate (Mbit per second) | text |  |
| Value | number | e.g. `Enter the amount in Mbit/s` |
| Outbound reserved bandwidth | dropdown |  |
| Source type | dropdown |  |
| Video size | dropdown |  |
| Number of running outputs | number | e.g. `Enter amount` |
| Running output utilization | number | e.g. `Enter number` |
| Running output type | dropdown |  |
| Inbound data transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Intra-region data transfer | text |  |
| Outbound data transfer | text |  |
| Data transfer to | dropdown |  |

---

## AWS Elemental MediaConvert
_Slug: `aws_elemental_mediaconvert`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Video Codec | dropdown |  |
| Video Quality Setting | dropdown |  |
| Video Resolution | dropdown |  |
| Video Frame Rate | dropdown |  |
| Normalization_Ratio | dropdown |  |
| Tier | dropdown |  |
| Output basic usage | number | e.g. `Enter the amount` |
| Unit | dropdown |  |

---

## AWS Elemental MediaLive
_Slug: `aws_elemental_medialive`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of inputs | text | e.g. `Enter number of inputs` |
| Active hours (On Demand) | text | e.g. `Enter number of hours` |
| Term | dropdown |  |
| Pipeline | dropdown |  |
| Input Type | dropdown |  |
| Resolution | dropdown |  |
| Bit Rate | dropdown |  |
| Number of outputs | text | e.g. `Enter number of outputs` |
| Output Type | dropdown |  |
| Video Quality | dropdown |  |
| Frame Rate | dropdown |  |
| Number of channels | text |  |
| Add-On functionality | dropdown |  |
| Unit | dropdown |  |
| Active hours | text | e.g. `Enter number of hours` |
| Channel Type (Codec + Resolution) | dropdown |  |

---

## AWS Elemental MediaPackage
_Slug: `ElementalMediaPackage`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of inputs per channel | text | e.g. `Enter amount` |
| Total duration of live streams per month | text |  |
| Value | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Ingest bitrate per input (Mbit per second) | text | e.g. `Enter amount in Mbit/s` |
| Average Number of viewers per hour | text | e.g. `Enter amount` |
| Average bitrate per viewer (Mbit per second) | text | e.g. `Enter bitrate in Mbit/s` |
| Cache/hit ratio | number | e.g. `Enter cache/hit ratio as a pecentage` |
| Hours of VOD content watched | text | e.g. `Enter amount` |
| Average bitrate (Mbit per second) | text | e.g. `Enter bitrate in Mbit/s` |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |
| VOD cache/hit ratio Enter cache/hit ratio as a pecentage | number | e.g. `Enter cache/hit ratio as a pecentage` |

---

## AWS Entity Resolution
_Slug: `EntityResolution`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Records | text |  |

---

## AWS Fargate
_Slug: `Fargate`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Operating system | dropdown |  |
| CPU Architecture | dropdown |  |
| Number of tasks or pods | text |  |
| Value | number |  |
| Unit | dropdown |  |
| Average duration | text |  |
| Amount of vCPU allocated | dropdown |  |
| Amount of memory allocated | number | e.g. `Enter the amount` |
| Amount of ephemeral storage allocated for Amazon ECS | text |  |

---

## AWS Fault Injection Service (FIS)
_Slug: `faultinjectorsimulator`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Experiments per Month | number | e.g. `Enter number of experiments` |
| Unit | dropdown |  |
| Average action-minutes per experiment | text | e.g. `Enter number of average action-minutes` |
| Average count of target accounts per experiment | text | e.g. `Enter number of average target accounts` |
| % of Experiments per Month with experiment report | number | e.g. `Enter %` |

---

## AWS Firewall Manager
_Slug: `firewallManager`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of protection policy | text | e.g. `Enter amount` |
| Number of aws account | text | e.g. `Enter amount` |
| Number of Configuration items recorded | text | e.g. `Enter amount` |
| Number of Config rule evaluations | text | e.g. `Enter amount` |
| Number of AWS Network Firewall endpoints | text |  |
| Usage per endpoint | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Data processed per month | number | e.g. `Enter amount` |
| Number of Web Access Control Lists (Web ACLs) utilized | text |  |
| Value | number | e.g. `Enter a number` |
| Number of Rules added per Web ACL | number | e.g. `Enter a number` |
| Number of domains stored | text | e.g. `Enter the amount` |
| DNS queries | number | e.g. `Enter query count` |
| Elastic Load Balancing (ELB) Usage | number | e.g. `Enter amount` |
| Elastic IP Usage | number | e.g. `Enter amount` |
| Number of Security groups | text | e.g. `Enter amount` |

---

## AWS Glue
_Slug: `Glue`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of DPUs for Apache Spark job | text | e.g. `Enter amount` |
| Duration for which Apache Spark ETL job runs | text |  |
| Value | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Number of DPUs for Python Shell job | text | e.g. `Enter amount` |
| Duration for which Python Shell job ETL runs | text |  |
| Number of DPUs for each provisioned interactive session | text | e.g. `Enter amount` |
| Duration for provisioned interactive sessions | text |  |
| Number of DPUs for each provisioned development endpoint | text | e.g. `Enter amount` |
| Duration for provisioned development endpoint | text |  |
| Duration for which Apache Spark ETL job with flexible execution runs | text |  |
| Number of M-DPUs for Ray ETL job | text | e.g. `Enter amount` |
| Duration for which Ray ETL job runs | text |  |
| Number of M-DPUs for each provisioned Ray interactive session | text | e.g. `Enter amount` |
| Duration for provisioned Ray interactive sessions | text |  |
| Number of Objects stored | number | e.g. `Enter the amount` |
| Number of access requests | number | e.g. `Enter the amount` |
| Number of interactive sessions for DataBrew | text | e.g. `Enter number of sessions` |
| Number of nodes consumed for DataBrew job | text | e.g. `Enter number of nodes` |
| Duration of DataBrew job | text |  |
| Number of crawlers | text |  |
| Duration for each crawler | text |  |
| Number of Workers | text |  |
| Duration for optimization (Compaction, Retention, Orphan File Deletion) | text |  |
| Duration for statistics collection | text |  |

---

## AWS IAM Access Analyzer
_Slug: `IAMAccessAnalyzer`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of accounts to monitor | text | e.g. `Enter amount` |
| Average roles per account | text | e.g. `Enter amount` |
| Average users per account | text | e.g. `Enter amount` |
| Number of analyzers per account | text | e.g. `Enter amount` |
| Number of requests to CheckNoNewAccess API | number | e.g. `Enter a number` |
| Unit | dropdown |  |
| Number of requests to CheckAccessNotGranted API | number | e.g. `Enter a number` |
| Number of resources to monitor | number | e.g. `Enter a number` |

---

## AWS IoT Analytics
_Slug: `iot-analytics`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of IoT devices (monthly) | text | e.g. `Enter number of IoT devices per month.` |
| Data generation by each device | number | e.g. `Enter the volume for each device per month.` |
| Unit | dropdown |  |
| Number of data pipelines (monthly) | text | e.g. `Enter number of data pipelines per month.` |
| Data queried per month | number | e.g. `Enter the volume of data queried per month.` |
| Number of queries (monthly) | text | e.g. `Enter the number of queries.` |
| Data scanned per query | number | e.g. `Enter data scanned per query.` |
| Analytics Compute Unit (ACU) type | dropdown |  |
| Average ACU execution time | number | e.g. `Enter the average ACU execution time.` |

---

## AWS IoT Core
_Slug: `IoTCore`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of devices (MQTT) | text |  |
| Connection duration | dropdown |  |
| Number of messages for a device | text |  |
| Average size of each message | text |  |
| Value | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Number of Shadow operations for a device | text |  |
| Average size of each record | text |  |
| Number of Registry requests | text |  |
| Number of rules triggered | text |  |
| Average number of actions executed per rule | text |  |
| Average number of rules triggered by a message | text |  |
| Number of devices (HTTP) | text |  |
| Number of devices (LoRaWAN) | text |  |

---

## AWS IoT Device Defender
_Slug: `IoTDeviceDefender`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of devices | text |  |
| Number of metrics (Rules) | text |  |
| Disconnect Duration | dropdown |  |
| Metric reporting frequency (Rules) | dropdown |  |
| Number of metrics (ML) | text |  |
| Metric reporting frequency (ML) | dropdown |  |

---

## AWS IoT Device Management
_Slug: `IoTDeviceManagement`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Fleet Index updates | text |  |
| Number of devices | text |  |
| Average size of each index update | text |  |
| Value | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Number of Fleet Index queries | text |  |
| Number of remote actions | text |  |
| Number of secure tunnels created | text |  |
| Number of Things registered | text |  |
| Number of Commands Executed | text |  |

---

## AWS IoT Events
_Slug: `iot-events`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of devices | text |  |
| Number of messages for a device including timer expiry messages | text |  |
| Number of event detector models per device | text |  |
| Average size of each message | text |  |
| Value | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Number of actions triggered per message | text |  |

---

## AWS IoT Greengrass
_Slug: `greengrass`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of greengrass core devices | text | e.g. `Enter number of greengrass core devices per month.` |
| Activity Period in minutes per month | text | e.g. `Enter activity period in minutes per month.` |
| MQTT topics with cloud as source (optional) | text | e.g. `Enter number of MQTT topics.` |
| Number of client devices per greengrass core device (optional) | text | e.g. `Enter number of client devices per greengrass core device.` |

---

## AWS IoT SiteWise
_Slug: `iot-sitewise`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of daily measurements | text |  |
| Number of tags or sensors | text |  |
| Cloud data availablity | text |  |
| Value | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Percentage of data that can be buffered at the edge (%) | number |  |
| Buffer period | number | e.g. `Enter amount` |
| Number of messages in response to egress API calls | text |  |
| Number of messages in response to API calls measured in 20 KB increments | text |  |
| Total computations of metrics and transforms | number |  |
| Volume of data (GB) | text |  |
| Enable 6 hour data export to customer owned S3 bucket | dropdown |  |
| Optimize your bandwidth usage | dropdown |  |
| Count of monthly active users | text |  |
| Cost of Egress from IoT Sitewise Pricing Tool | text |  |

---

## AWS Key Management Service
_Slug: `KMS`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of customer managed Customer Master Keys (CMK) | text |  |
| Number of symmetric requests | text |  |
| Number of asymmetric requests except RSA 2048 | text | e.g. `Enter amount` |
| Number of asymmetric requests involving RSA 2048 | text | e.g. `Enter amount` |
| Number of ECC GenerateDataKeyPair requests | text | e.g. `Enter amount` |
| Number of RSA GenerateDataKeyPair requests | text | e.g. `Enter amount` |

---

## AWS Lake Formation
_Slug: `LakeFormation`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Data scanned | number | e.g. `Enter data scanned` |
| Unit | dropdown |  |
| Storage usage in a month (in millions) | text |  |
| Requests in a month (in millions) | text |  |
| Number of tables | text |  |
| Number of small files ingested per table per day | text |  |
| Size of small files (less than 64MB) | text |  |
| Value | number |  |

---

## AWS Lambda
_Slug: `Lambda`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Architecture | dropdown |  |
| Number of requests | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Duration of each request (in ms) | text | e.g. `Enter duration in ms` |
| Amount of memory allocated | text |  |
| Value | number | e.g. `Enter amount` |
| Amount of ephemeral storage allocated | text |  |
| Concurrency | text | e.g. `Enter amount` |
| Time for which Provisioned Concurrency is enabled | text |  |
| Duration of each provisioned request (in ms) | text | e.g. `Enter duration in ms` |
| Time for which SnapStart is enabled | text |  |
| Number of cold-starts (i.e. SnapStart restores) Info: | text | e.g. `Enter amount` |
| Invoke Mode | dropdown |  |
| Number of cold-starts (i.e. SnapStart restores) Enter amount | text | e.g. `Enter amount` |

---

## AWS Mainframe Modernization
_Slug: `aws_mainframe_modernization`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of instances | text |  |
| Instance type | dropdown |  |
| Monthly utilization | number | e.g. `Enter number` |
| Unit | dropdown |  |

---

## AWS Migration Hub Refactor Spaces
_Slug: `migration-hub`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Environments | text |  |
| Number of Hours | text |  |
| API Requests | number | e.g. `Enter number of API requests in units selected` |
| Unit | dropdown |  |
| Data processed per Transit Gateway attachment | number | e.g. `Enter amount` |
| Rest Requests | number | e.g. `Enter number of REST API requests in units selected` |
| Cache memory size (GB) | dropdown |  |
| Number of Network Load Balancers | text |  |
| Processed bytes per NLB for TCP | text |  |
| Value | number | e.g. `Enter amount` |
| Average number of new TCP connections | number | e.g. `Enter amount` |
| Average TCP connection duration | text |  |
| Processed bytes per NLB for UDP | text |  |
| Average number of new UDP Flows | number | e.g. `Enter amount` |
| Average UDP Flow duration | text |  |
| Processed bytes per NLB for TLS | text |  |
| Average number of new TLS connections | number | e.g. `Enter amount` |
| Average TLS connection duration | text |  |

---

## AWS Network Firewall
_Slug: `networkfirewall`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of AWS Network Firewall endpoints | text |  |
| Monthly usage per endpoint | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Number of Network Firewall secondary endpoints | text |  |
| Usage per secondary endpoint | number | e.g. `Enter amount` |
| Data processed per month | number | e.g. `Enter amount` |
| Advanced Inspection Monthly usage per endpoint Value | number | e.g. `Enter amount` |

---

## AWS Payment Cryptography
_Slug: `paymentcryptography`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of API requests | number |  |
| Unit | dropdown |  |
| Number of active keys | text |  |

---

## AWS PCS
_Slug: `pcs`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of PCS Clusters | text |  |
| Slurm Controller Size | dropdown |  |
| Length of time cluster is running | number | e.g. `Enter number` |
| Unit | dropdown |  |
| Will you be enabling Slurm accounting? | dropdown |  |
| Number of standard nodes | text |  |
| Length of time each node is running | number | e.g. `Enter number` |
| Number of advanced nodes | text |  |

---

## AWS Private Certificate Authority
_Slug: `certificateManager`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Private CAs | text | e.g. `Enter Number of private CA` |
| Number of general purpose mode private certificates issued | text | e.g. `Enter Number` |
| Number of certificates used with ACM-integrated services | text | e.g. `Enter Number` |
| Number of short lived certificate mode private certificates issued | text | e.g. `Enter Number` |
| Number of OCSP responses per Month | text | e.g. `Enter Amount` |
| Number of OCSP Queries per hour | text | e.g. `Enter Amount` |

---

## AWS Resilience Hub
_Slug: `resiliencehub`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of applications assessed for resilience | text | e.g. `Enter number of applications assessed for resilience` |

---

## AWS Secrets Manager
_Slug: `SecretsManager`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of secrets | text | e.g. `Enter number of secrets` |
| Average duration of each secret | text |  |
| Value | number | e.g. `Enter the average duration for each secret` |
| Unit | dropdown |  |
| Number of API calls | number | e.g. `Enter number of API calls made` |

---

## AWS Security Hub
_Slug: `securityHub`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Accounts | text | e.g. `Enter Number of Accounts` |
| Number of Security Checks per Account | text | e.g. `Enter Number of Security Checks per Account` |
| Number of Finding Ingested per Account | text | e.g. `Enter Number of Finding Ingestions per Account` |
| Number of Automation Rules | text | e.g. `Enter the number of automation rules per Account` |
| Number of criteria in each automation rule | text | e.g. `Enter the number of criteria in each automation rule` |

---

## AWS Service Catalog
_Slug: `servicecatalog`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of API calls | number | e.g. `Enter number of API calls` |
| Unit | dropdown |  |

---

## AWS Shield
_Slug: `shield`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Cloud Front Usage | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Elastic Load Balancing (ELB) Usage | number | e.g. `Enter amount` |
| Elastic IP Usage | number | e.g. `Enter amount` |
| Global Accelerator Usage | number | e.g. `Enter amount` |

---

## AWS SimSpace Weaver
_Slug: `simspaceweaver`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of instances | text |  |
| Usage | number |  |
| Unit | dropdown |  |

---

## AWS Snowball
_Slug: `aws_snowball`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Device type | dropdown |  |
| Pricing options | dropdown |  |
| Payment duration | dropdown |  |
| Select Dimension | dropdown |  |
| Number of devices | text | e.g. `Enter the number of devices required` |
| Do you want to add Amazon S3 compatible storage on the device(s) | dropdown |  |
| Export storage amount | number | e.g. `Enter data transfer amount` |
| Unit | dropdown |  |
| Number of days device is required | text | e.g. `Enter the number days` |

---

## AWS Step Functions
_Slug: `StepFunctions`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Workflow requests | text |  |
| Value | number | e.g. `Enter average number of workflow requests` |
| Unit | dropdown |  |
| State transitions per workflow | text | e.g. `Enter average number of state transitions per workflow` |
| Duration of each workflow | text | e.g. `Please enter duration in Milliseconds ` |
| Memory consumed by each workflow | text |  |

---

## AWS Storage Gateway
_Slug: `StorageGateway`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Data written to AWS file storage by your gateway | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Inbound Data Transfer | text |  |
| Data transfer from | dropdown |  |
| Enter Amount | number | e.g. `Enter amount` |
| Data amount | dropdown |  |
| Intra-Region Data Transfer | text |  |
| Outbound Data Transfer | text |  |
| Data transfer to | dropdown |  |
| Hours used by your gateway per month | text | e.g. `Enter amount` |
| Data written to AWS storage by your gateway | number | e.g. `Enter amount` |
| Volume storage | number | e.g. `Enter amount` |
| Data written to AWS tape storage by your gateway | number | e.g. `Enter amount` |
| Amount of data stored in virtual tape library (Amazon S3) | number | e.g. `Enter amount` |
| Amount of virtual tape data (archived in S3 Glacier) | number | e.g. `Enter amount` |
| Amount of virtual tape data (archived in S3 Glacier Deep Archive) | number | e.g. `Enter amount` |
| Amount of virtual tape data retrieved from S3 Glacier | number | e.g. `Enter amount` |
| Amount of tape data moved from S3 Glacier to S3 Glacier Deep Archive | number | e.g. `Enter amount` |
| Amount of tape data deleted early (within 90 days) from S3 Glacier | number | e.g. `Enter amount` |
| Amount of tape data deleted early (within 180 days) from S3 Glacier Deep Archive | number | e.g. `Enter amount` |

---

## AWS Systems Manager
_Slug: `SystemsManager`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Frequency of OpsItems (operational work items) | text |  |
| Value | number | e.g. `Enter number of OpsItems` |
| Unit | dropdown |  |
| Frequency of Get, Describe, Update, and GetOpsSummary API requests | number | e.g. `Enter number of API requests for your OpsItems` |
| Targets | text | e.g. `Enter number of targets` |
| Application configurations | text | e.g. `Enter number of application configurations` |
| Frequency of configuration requests | number | e.g. `Enter number of configuration requests` |
| Frequency of configurations received | number | e.g. `Enter number of configurations received` |
| Standard parameters | text | e.g. `Enter number of standard parameters` |
| Advanced parameters | text | e.g. `Enter number of advanced parameters` |
| Frequency of API interactions per parameter | text |  |
| Number of on-premises instances | text | e.g. `Enter number of on-premises instances (value entered must be greater than 1000 if not using advanced features)` |
| Percentage of the month when instances are registered and running | number | e.g. `Enter average percentage` |
| Non-AWS/third-party software packages stored | text | e.g. `Enter number of non-AWS/third-party software packages` |
| Average size of non-AWS/third-party software packages | number | e.g. `Enter average size for non-AWS/third-party software packages` |
| Frequency of Get/Describe API requests for non-AWS/third-party software packages | number | e.g. `Enter number of Get/Describe API requests` |
| Frequency of out of region or on-premises installs | text |  |
| Frequency of steps | number | e.g. `Enter number of steps` |
| aws:executeScript steps | text | e.g. `Enter number of aws:executeScript steps per month` |
| Average aws:executeScript step duration | text |  |
| Playbook attachments stored | text | e.g. `Enter number of playbook attachments stored` |
| Average size of playbook attachments | number | e.g. `Enter average size for each playbook attachment` |
| Number of System Manager managed node hours | text | e.g. `Enter number of hours` |
| Response plans | text | e.g. `Enter number of response plans` |
| Hours per response plan | text |  |

---

## AWS Transfer Family
_Slug: `TransferFamily`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Total number of endpoints with AS2 enabled | text | e.g. `Enter the total number of endpoints with AS2 enabled` |
| Number of AS2 messages sent per month | text | e.g. `Enter the number of messages sent` |
| Number of AS2 messages received per month | text | e.g. `Enter the number of messages received` |
| Total number of server endpoints with SFTP enabled | text | e.g. `Enter the total number of endpoints with SFTP enabled` |
| Data uploaded per month over SFTP server endpoints | number | e.g. `Enter amount of data` |
| Unit | dropdown |  |
| Data downloaded per month over SFTP server endpoints | number | e.g. `Enter amount of data` |
| Data uploaded per month over SFTP to be decrypted using PGP | number | e.g. `Enter amount of data` |
| Number of connector calls | text | e.g. `Enter the connector calls` |
| Data sent or retrieved per month using SFTP connectors | number | e.g. `Enter amount of data` |
| Total number of endpoints with FTPS enabled | text | e.g. `Enter the total number of endpoints with FTPS enabled` |
| Data uploaded per month over FTPS | number | e.g. `Enter amount of data` |
| Data downloaded per month over FTPS | number | e.g. `Enter amount of data` |
| Total number of endpoints with FTP enabled | text | e.g. `Enter the total number of endpoints with FTP enabled` |
| Data uploaded per month over FTP | number | e.g. `Enter amount of data` |
| Data downloaded per month over FTP | number | e.g. `Enter amount of data` |
| Total number of web app units | text | e.g. `Enter the total number of web apps units` |

---

## AWS Web Application Firewall (WAF)
_Slug: `WAF`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Web Access Control Lists (Web ACLs) utilized | text |  |
| Value | number | e.g. `Enter a number` |
| Unit | dropdown |  |
| Number of Rules added per Web ACL | number | e.g. `Enter a number` |
| Number of Rule Groups per Web ACL | text |  |
| Number of Rules inside each Rule Group | number | e.g. `Enter a number` |
| Number of Managed Rule Groups per Web ACL | text |  |
| Number of web requests received across all web ACLs | number | e.g. `Enter a number` |

---

## AWS X-Ray
_Slug: `xray`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of requests per month | text | e.g. `Enter number of requests per month.` |
| Sampling rate | number |  |
| Number of queries per month | text | e.g. `Enter number of queries per month.` |
| Traces retrieved per query | text | e.g. `Enter number of traces retrieved per query.` |
| Add X-Ray Insights | dropdown |  |

---

## Elastic Load Balancing
_Slug: `ElasticLoadBalancing`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Number of Application Load Balancers | text |  |
| Processed bytes (Lambda functions as targets) | text |  |
| Value | number | e.g. `Enter amount` |
| Unit | dropdown |  |
| Processed bytes (EC2 Instances and IP addresses as targets) | text |  |
| Average number of new connections per ALB | number | e.g. `Enter amount` |
| Average connection duration | text |  |
| Average number of requests per second per ALB | text | e.g. `Enter amount` |
| Average number of rule evaluations per request | text | e.g. `Enter amount` |
| Number of Network Load Balancers | text |  |
| Processed bytes per NLB for TCP | text |  |
| Average number of new TCP connections | number | e.g. `Enter amount` |
| Average TCP connection duration | text |  |
| Processed bytes per NLB for UDP | text |  |
| Average number of new UDP Flows | number | e.g. `Enter amount` |
| Average UDP Flow duration | text |  |
| Processed bytes per NLB for TLS | text |  |
| Average number of new TLS connections | number | e.g. `Enter amount` |
| Average TLS connection duration | text |  |
| Number of Availability Zones that Gateway Load Balancer is deployed to | text |  |
| Total processed bytes | text |  |
| Average number of new connections/flows | number | e.g. `Enter amount` |
| Average connection/flow duration | text |  |
| Number of Gateway Load Balancer Endpoints | text |  |
| Number of Classic Load Balancers | text |  |
| Processed bytes per CLB | text |  |

---

## Windows Server and SQL Server on Amazon EC2
_Slug: `EC2WinSQL`_

| Field | Type | Options / Notes |
|-------|------|-----------------|
| Machine description | text | e.g. `Describe your machine specification` |
| Operating system | dropdown |  |
| SQL Server edition (BYOL) | dropdown |  |
| Storage amount (GB) | number |  |
| IOPS | number | e.g. `Enter IOPS - optional` |
| Throughput (MiB/s) | number | e.g. `Enter throughput - optional` |
| Volume type | dropdown |  |
| Amazon EC2 instance type Info: | text |  |
| Number of vCPUs Info: | text | e.g. `Enter the number of vCPUs` |
| Memory (GiB) | text | e.g. `Enter the number of Memory in gibibytes` |
| Optimize vCPUs (BYOL) Info: | dropdown |  |
| Quantity | text | e.g. `Enter amount` |
| Number of passive instances Info: | number |  |
| Pricing model | text |  |
| Reservation term | text |  |
| Payment options | text |  |
| Enter IOPS - optional | number | e.g. `Enter IOPS - optional` |
| Number of vCPUs Enter the number of vCPUs | text | e.g. `Enter the number of vCPUs` |
| Number of passive instances | number |  |

---
