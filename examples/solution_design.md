# Solution Architecture

The proposed architecture is for a multi-agent system Covenants Monitoring. The architecture considers AWS solution guidance and well architected best practices.

- https://aws.amazon.com/solutions/guidance/automating-tasks-using-agents-for-amazon-bedrock/ 
- https://aws.amazon.com/solutions/guidance/agentic-workflow-assistants-on-aws/ 
- https://aws.amazon.com/architecture/well-architected/

The steps outlined below indicate the different flows through this architecture. Human oversight is strategically positioned at critical decision points across all three flows to ensure accuracy, compliance, and appropriate business judgment.

## FLOW 1: FA CONTRACT DIGITIZATION PROCESS
1. On-Premises → S3 - External system uploads FA contract document
2. S3 → EventBridge - S3 event notification triggered on document upload
3. EventBridge → ECS (document-classifier) - Routes event to document classification task
4. ECS → Textract - Requests extraction of first 1000 characters for classification
5. Textract → ECS - Returns text sample
6. ECS → Bedrock - Document Classification Agent processes sample - Sends text to Claude Sonnet for type identification
7. Bedrock → ECS - Returns document classification with confidence score
8. ECS → DynamoDB - Writes classification metadata
9. ECS → EventBridge - Publishes DocumentClassified event
10. EventBridge → Step Functions - Triggers FA_Contract_Processing workflow
11. Step Functions → ECS (text-extractor) - Invokes full OCR processing task
12. ECS → Textract - Initiates complete document text extraction, Requests table and form data extraction
13. Textract → ECS - Returns full document text and structured data
14. ECS → S3 - Writes raw text and structured layout data
15. Step Functions → ECS (covenant-extractor) - Invokes Covenant Extraction Agent
16. ECS → S3 - Retrieves document text and structured data
17. ECS → Bedrock - Covenant Extraction Agent constructs detailed prompt, Requests extraction of covenant terms with full context
18. Bedrock → ECS - Returns structured covenant data (type, threshold, operator, frequency, formula), ECS validates extracted data
Note: Human review is automatically triggered if classification confidence < the configured threshold, e.g., 85% or if covenant extraction identifies complex/ambiguous clauses. Analysts receive SNS notifications with original document access and AI-generated extractions for verification.
19. Step Functions → ECS (parallel: 3 tasks) - Parallel state executes simultaneously:
  - ECS → DynamoDB: Metadata update
  - ECS → Aurora: Covenant definitions storage
  - ECS → CommC API: External notification
20. ECS → SNS - Publishes completion notification
21. SNS → Subscribers - Delivers notifications to email and downstream systems
22. Step Functions → CloudWatch/X-Ray - Logs execution summary and closes trace

## FLOW 2: COVENANT MONITORING PROCESS
1. EventBridge → ECS (schedule-batcher) - Cron rule triggers monitoring job
2. ECS → DynamoDB - Queries all active covenant schedules - Batches into groups of 100 for parallel processing
3. ECS → Step Functions (multiple workflows) - Starts parallel workflow executions for each batch
4. Step Functions → ECS (schedule-retriever) - Map state processes schedules in parallel
5. ECS → DynamoDB - Retrieves schedule details and covenant definitions
6. ECS → ElastiCache - Checks for cached results to avoid redundant processing
7. Step Functions → ECS (document-gatherer) - Retrieves financial documents if not cached
8. ECS → S3 - Checks for recently processed financial documents
9. ECS → Secrets Manager - Retrieves DaaS API credentials (if documents needed)
10. ECS → DaaS API - Downloads latest financial documents
11. ECS → S3 - Writes downloaded documents
12. ECS → Textract - Financial Analysis Agent extracts tables from financial documents
13. Textract → ECS - Returns structured financial data
14. ECS → Bedrock - Financial Analysis Agent identifies key metrics, Requests structured extraction of financial KPIs
15. Bedrock → ECS - Returns financial metrics with confidence scores
16. Step Functions → ECS (covenant-calculator) - Invokes calculation task with covenant definitions
17. ECS (Internal Processing) - Calculates covenant ratios (DSCR, LVR, Interest Cover)
18. Step Functions → ECS (compliance-evaluator) - Assesses compliance status
19. ECS (Internal Processing):
  - Compares calculated values against thresholds
  - Determines status: Compliant, Near-Breach, or Breach
  - Classifies severity for breaches
20. Step Functions → ECS (breach-classifier) [If breach detected] - Routes to breach handling workflow
21. ECS → Bedrock [Breach handling] - Analyzes breach context, Requests risk assessment and recommended actions
22. Bedrock → ECS - Returns breach analysis with business impact assessment
23. ECS → CommC API - Creates work item for breach
24. CommC API → ECS - Returns work item ID
25. ECS → Aurora - Stores work item reference
26. ECS → SNS - Publishes alerts based on breach severity
Note: All breach detections require mandatory human review before any corrective action is taken. Credit analysts receive work items containing breach details, historical context, and AI-generated risk assessments.
27. SNS → Subscribers - Delivers notifications via email, SMS
28. Step Functions → ECS (parallel: 3 tasks) - Parallel state executes simultaneously:
  - ECS → Aurora: Writes monitoring results
  - ECS → CommC API: Updates schedule status
  - ECS → SNS: Publishes summary notifications
29. Step Functions (Internal Processing) - Aggregates batch results, Calculates batch statistics
30. Step Functions → CloudWatch/X-Ray - Writes execution summary and closes trace

## FLOW 3: COVENANT GENERATION PROCESS
1. CCL → API Gateway - Credit officer initiates covenant generation request 
2. API Gateway (Internal Processing) - Validates OAuth 2.0 JWT token - Validates request payload 
3. API Gateway → ECS (request-handler) - Invokes request handling task
4. ECS (Internal Processing) - Validates business rules - Generates correlation ID for tracking
5. ECS → DynamoDB - Checks cache for recent identical requests
6. ECS → API Gateway → CCL - Returns 202 Accepted with requestId and status URL
7. ECS → Step Functions - Starts Covenant_Generation_Workflow
8. Step Functions → ECS (policy-analyzer) - Invokes Policy Analysis Agent
9. ECS (Internal Processing) - Constructs semantic search query 
10. ECS → OpenSearch - Searches policy knowledge base
11. OpenSearch → ECS - Returns top 10 policy sections with semantic ranking
12. ECS → S3 - Retrieves full policy documents for context
13. ECS → Bedrock - Policy Analysis Agent sends combined context, Requests extraction of applicable covenant requirements
14. Bedrock → ECS - Returns required and optional covenants with policy references
15. Step Functions → ECS (structure-generator) - Invokes Structure Generation Agent
16. ECS → Aurora - Queries peer benchmark statistics, Filters by industry and risk rating
17. Aurora → ECS - Returns statistical aggregates (median, P25, P75)
18. ECS → Bedrock - Structure Generation Agent sends borrower profile + policy requirements + benchmarks, Requests covenant structure recommendations
19. Bedrock → ECS - Returns covenant structure with measurement frequencies and rationale
20. Step Functions → ECS (threshold-calculator) - Invokes Threshold Optimization Agent
21. ECS (Internal Processing)
  - Calculates base threshold from policy minimums
  - Applies risk rating adjustments
  - Adds prudential safety buffer (10%)
22. ECS → Aurora - Queries GDW data for market conditions, Compares proposed thresholds to peer benchmarks
23. ECS → Bedrock - Threshold Optimization Agent sends calculations, Requests validation and rationale
24. Bedrock → ECS - Returns validated thresholds with alternatives and risk trade-offs
25. Step Functions → ECS (language-generator) - Invokes Legal Language Agent
26. ECS → S3 - Retrieves legal templates based on covenant types
27. ECS → Bedrock - Legal Language Agent sends covenant specifications + templates, Requests formal legal language generation
28. Bedrock → ECS - Returns legal clauses with calculation definitions
29. ECS (Internal Processing) - Validates regulatory compliance (ASIC guidelines, accounting standards)
30. Step Functions → ECS (package-assembler) - Combines all component outputs
31. ECS (Internal Processing) - Creates comprehensive covenant package, Generates explainability layer with decision trail
32. ECS → DynamoDB - Writes complete package 
33. ECS → ElastiCache - Caches package 
34. Step Functions → ECS (quality-validator) - Invokes Quality Validation Agent
35. ECS (Internal Processing) - Performs completeness checks, Validates policy compliance
36. ECS → Bedrock - Quality Validation Agent sends full package, Requests quality evaluation
37. Bedrock → ECS - Returns quality score and recommendations
38. Step Functions (Decision Point)
  - If score >= 0.85: Proceed to human review
  - If score < 0.85: Loop back to generation (max 2 iterations)
39. Step Functions (Wait State) - Enters Task Token state for human approval
40. ECS → Parameter Store - Retrieves CCL webhook URL
41. ECS → CCL (webhook) - Sends notification with task token and result URL
42. CCL → API Gateway - Fetches covenant package via GET request
43. API Gateway → ECS → DynamoDB - Retrieves package
44. ECS → API Gateway → CCL - Returns complete covenant package
45. CCL (Human Review)
  - Displays recommendations to credit officer
  - Shows rationale, alternatives, legal language
  - Officer reviews (2-30 minutes)
Note: All covenant recommendations require mandatory human approval. Officers review complete 
packages including rationale, alternatives, legal language, and benchmark comparisons. Average 
review time is 2-30 minutes depending on loan complexity.
46. CCL → API Gateway - Officer approves
47. API Gateway → ECS (approval-handler) - Processes approval decision
48. ECS → Step Functions - Calls SendTaskSuccess to resume workflow
49. Step Functions → ECS (covenant-finalizer) - Invokes finalization task
50. ECS → Secrets Manager - Retrieves CommC OAuth token
51. ECS (Internal Processing) - Prepares covenant schedule data in CommC format
52. ECS → CommC API - Creates new covenant schedule
53. CommC API → ECS - Returns schedule ID
54. ECS → Aurora - Writes complete audit trail to generation_audit_log
55. ECS → DynamoDB - Updates final status
56. ECS → ElastiCache -Clears temporary cache entries
57. ECS → SNS - Publishes completion event
58. SNS → Subscribers - Delivers notifications to stakeholders
59. Step Functions → CloudWatch/X-Ray - Logs execution summary with timing metrics, Closes distributed trace 
