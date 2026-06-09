# AWS GenAI Reference Summary

Distilled from AWS whitepapers and prescriptive guidance documents.
Use this file instead of `@/docs` to reduce context load while retaining
the key frameworks, checklists, and design principles needed for funding proposals.

---

<!-- Source: agentic-ai-economics.pdf -->

## Agentic AI Economics – Reference Sheet

## Decision Framework: Task Assessment for Agentic AI

- **Complexity**: Use agentic if contextual understanding, nuanced interpretation, or adaptive response required; avoid for purely mechanical/calculational tasks
- **Standardization**: Agentic if context adaptation needed; traditional automation if no learning required
- **Volume**: Agentic for autonomous activities; traditional for high-volume consistent tasks; low-volume high-value decisions may justify agentic for quality, not cost
- **Value**: Agentic for high-value outcomes needing human-like capability; traditional for deterministic repeated tasks

## Autonomy Level Selection Matrix

| Level | Risk Profile | Error Tolerance | Use Cases |
|---|---|---|---|
| Fully Autonomous | Low | 1–2% | Data categorization, doc routing, report gen |
| Human in the Loop | Medium | <0.5% | Draft responses, claims processing, content moderation |
| Co-pilot | High | Near-zero | Strategic planning, risk assessments, investment decisions |
| Human-led + Agent Support | Critical | Zero | Legal, medical, regulatory compliance |

**Trade-off factors:**
- Cost efficiency: Fully autonomous > HITL > Co-pilot > Human-led
- Scalability: Fully autonomous = unlimited; Human-led = limited
- Complexity handling: Fully autonomous = simple; Human-led = critical tasks only

## ROI / Cost Baseline Framework

**Five cost categories to baseline before investment:**
1. **Labor**: Fully loaded rate = salary + 25–40% benefits + 5–15% training + 15–25% mgmt overhead
2. **Performance/Consistency**: 20–50% productivity range; 15–25% absenteeism buffer; 10–40% efficiency loss from inconsistency
3. **Technology/Infrastructure**: $50–500/user/month software; $200–1,000/employee/month workspace
4. **Opportunity costs**: Lead loss 50–90% from slow response; innovation constrained by routine work
5. **Risk/Defect costs**: $50–5,000 per error; rework = 1.5–4× original cost; human error = 2–15% of total ops cost

**Break-even inputs required:** Implementation cost + monthly fixed costs + per-transaction costs + seasonal variation + learning curve timeline

## Success Measurement (4-Step Methodology)

1. **Foundation**: Establish full cost baseline across all 5 categories; select autonomy level and set error tolerance thresholds
2. **Targets**: Set architecture targets emphasizing learning-capable systems; define ROI timeline with break-even analysis; include agent termination decision points
3. **Track Metrics**: Financial (cost savings vs. baseline), operational (error rates, speed, consistency), strategic (learning/adaptation over time)
4. **AgentOps**: Integrate continuous human feedback loop; monitor shift toward outcome-based model; use Amazon CloudWatch for real-time monitoring

## Key AWS Service Recommendations

- **Amazon Bedrock**: Multi-FM access for intelligent model routing by cost + risk profile; supports human feedback integration
- **AWS Lambda**: Event-driven architecture for agentic workflows
- **Amazon CloudWatch**: Operational monitoring and performance tracking
- **AWS Marketplace**: Pay-per-outcome enabler; pre-built agents with usage-based pricing; enables rapid experimentation without capital commitment

## Outcome-Based Pricing Model

**When to use over traditional upfront:**
- Traditional model anti-patterns: linear cost scaling, fixed costs regardless of performance, quality degradation under budget cuts
- Outcome model triggers: need for variable cost structure, volume uncertainty, desire to shift financial risk to provider

**AWS Marketplace as enabler:**
- Test multiple agents without capital investment
- Switch providers based on measured performance
- Tie payments to: successful hires, quality metrics, efficiency gains, productivity improvements

## Human Feedback Integration Patterns

- **Behavioral learning**: Agents mirror successful human communication; internalize quality via corrections/approvals
- **Continuous learning**: Dynamic model updating from real-time feedback; human-guided training transfers expert knowledge
- **Risk-weighted feedback**: Prioritize human input by error impact and business consequence
- **Cost trigger**: Use HITL when cost of failure > cost of human review

## Anti-Patterns to Avoid

- Implementing static AI tools that cannot adapt, remember context, or improve (primary cause of AI implementation failure per ISG 2025)
- Simplistic cost comparison (salary vs. API cost) without total economic impact
- Choosing fully autonomous for medium/high-risk processes
- One-time deployment without continuous feedback integration
- Reducing budgets without process improvements (causes quality degradation cycle)
- Evaluating agents on feature lists rather than outcome delivery and learning capability

## Benchmark Case Study: Recruitment ROI

| Metric | Scenario A (45-min human) | Scenario B (15-min human) | Agentic AI |
|---|---|---|---|
| Cost/application | $45 | $15 | $2.50 |
| Daily capacity | 10–11 | 32 | 288 |
| Error rate | 5% | 5% | 2% |
| Monthly savings (500 apps) | $19,833 | $4,833 | — |
| Break-even | 1.16 months | 4.76 months | — |

- Agent remains viable even vs. optimized human ops
- Structural advantages persist: 24/7 availability, zero fatigue, consistent criteria, instant candidate response

## AI Implementation Success Patterns

- Start with learning-capable systems, not static tools
- Use comprehensive partner ecosystems rather than building independently
- Integrate deeply into workflows vs. standalone deployment
- Measure everything including risk impact, not just cost
- Scale based on proven results; decompose jobs into tasks before automating
- Use outcome-based financing to fund transformation without upfront capital risk


---

<!-- Source: agentic-ai-foundations.pdf -->

## Three Pillars of Modern Software Agents

- **Autonomy** — operates without continuous human supervision; makes decisions from internal state/context
- **Asynchronicity** — event-driven, non-blocking; enables loose coupling and real-time coordination
- **Agency** (the differentiator) — goal-directed behavior + delegated intent + contextual reasoning; without this, a system is merely a reactive service

## Agent Cognitive Architecture (Perceive → Reason → Act)

- **Perceive**: ingests multimodal input (text, audio, sensor); performs feature extraction → semantic interpretation
- **Reason**: core submodules — Memory (short/long-term), Knowledge Base, Goals & Plans, Decision-Making arbitration
- **Act**: Actuators (physical), Execution (API calls, commands), Tools (search, code, calc) — outputs feed back into perceive loop

## LLM-Enhanced Agent: Key Enhancements Over Symbolic Agents

- LLM replaces static plan libraries → dynamic chain-of-thought reasoning
- Tool use via ReAct prompting (no hardcoded logic)
- Prompt context encodes memory, goals, plans at runtime
- Few-shot in-context learning reduces need for retraining

## Long-Term Memory Patterns for LLM Agents

- **Agent Store** — vector DB / object store; inject relevant memories into prompt at runtime
- **RAG** — semantic retrieval grounds generation in external/private knowledge
- **Prompt Chaining** — pass plan state + prior outcomes between calls
- **Fine-tuning / Continued Pretraining** — embed domain behavior into model weights; reduces prompt length

## Nwana's Agent Attribute Checklist (Evaluation Framework)

- [ ] Autonomy — operates without direct intervention
- [ ] Social ability — communicates with agents or humans
- [ ] Reactivity — perceives and responds to environment timely
- [ ] Proactivity — goal-directed, takes initiative
- [ ] Adaptability / Learning — improves via experience
- [ ] Mobility — can move across environments/networks

## Comparison Matrix: Traditional AI vs. Software Agents vs. Agentic AI

| Dimension | Traditional AI | Software Agents | Agentic AI |
|---|---|---|---|
| Execution | Batch/synchronous | Event-driven/scheduled | Async + goal-driven |
| Autonomy | Low | Medium (bounded) | High (adaptive) |
| Proactivity | Rare | Partial | Core attribute |
| Decision-making | Inference only | Rule/script-based | Contextual LLM-enhanced |
| Delegated intent | None | Partial/limited scope | Full — across services/users |
| Memory/context | Stateless | Moderate state | High — memory + env models |
| Infrastructure role | Embedded in apps | Middleware layer | Composable agent mesh |

## Actor Model Principles (Architectural Foundation)

- Isolation of state and behavior per entity
- Asynchronous message passing only (no shared state)
- Dynamic task creation and delegation
- Directly maps to modern serverless + event-driven agent design

## Agent Purpose / Use Case Selection Triggers

Use agentic AI when the problem requires:
- **Delegated intent** — user expresses goal, not procedure
- **Dynamic environments** — real-time data, unpredictable conditions
- **Cognitive load reduction** — continuous monitoring, high-volume decisions
- **Distributed intelligence** — multi-agent coordination across domains (e.g., supply chain nodes)
- **Purposeful action** — revise beliefs, escalate, defer based on feedback

## Anti-Patterns to Avoid

- Treating agents as glorified scripts — missing agency (goal-direction) makes them reactive services, not agents
- Relying solely on in-context memory — context window limits require external memory (RAG/Agent Store)
- Hardcoding plan libraries — eliminates adaptability; use LLM-driven dynamic planning instead
- Synchronous, blocking agent calls — breaks asynchronicity pillar; use event-driven patterns

## AWS Service Anchors (from series references)

- **Amazon Bedrock Agents** — managed agent runtime with tool use, memory, orchestration
- **Amazon Q Developer** — agentic coding/dev assistant use case
- **Strands Agents SDK** — open-source SDK for building custom agents on AWS

## Series Roadmap (Next Guides — Scope Reference)

| Guide | Focus |
|---|---|
| Operationalizing Agentic AI on AWS | Org strategy, enterprise scaling |
| Agentic AI Patterns & Workflows on AWS | Blueprint patterns, orchestration |
| Agentic AI Frameworks, Protocols & Tools | SDKs, protocols, toolkits |
| Serverless Architectures for Agentic AI | Serverless-native AI architecture |
| Multi-Tenant Architectures for Agentic AI | Hosting models, control planes |


---

<!-- Source: agentic-ai-frameworks.pdf -->

## Framework Selection Matrix

| Framework | AWS Integration | Multi-Agent | Workflow Complexity | Production Deployment | Learning Curve |
|---|---|---|---|---|---|
| Amazon Bedrock Agents | Strongest | Adequate | Adequate | Fully managed | Low |
| Strands Agents | Strongest | Strong | Strongest | DIY | Moderate |
| LangChain/LangGraph | Adequate | Strong | Strongest | Platform or DIY | Steep |
| CrewAI | Weak | Strong | Adequate | DIY | Moderate |
| AutoGen | Weak | Strong | Strong | DIY | Steep |

## When to Use Each Framework

- **Amazon Bedrock Agents** — No infra management; config-driven (console/API); tight Bedrock Knowledge Bases + Guardrails integration; teams without deep AI build capacity
- **Strands Agents** — AWS-native autonomous workflows; flexible model selection; MCP native; production-grade security/compliance; AWS Transform for .NET proven at scale
- **LangChain/LangGraph** — Complex state machines; existing Python/ML stack; largest pre-built component ecosystem; graph-based workflow visualization needed
- **CrewAI** — Role-based multi-agent teams; explicit task delegation; human team analogy useful for stakeholders; 70% faster code modernization, 90% processing reduction in pilots
- **AutoGen** — Conversational agent reasoning; async/event-driven patterns; optional human-in-the-loop; code generation/execution workloads

## Tool Categories & Selection Strategy

- **Protocol-based (MCP)** — Use as primary foundation for: cross-framework reuse, security-sensitive tools, remote production execution; supports OAuth 2.0/2.1, permission scoping
- **Framework-native tools** — Use only for: rapid prototyping, simple non-critical ops, framework-specific functionality
- **Meta-tools** — Workflow (state/branching/retry), Agent graph (delegation/aggregation), Memory (vector stores/knowledge bases/conversation history)

## MCP Deployment Models

| Model | Ideal For | Notes |
|---|---|---|
| Local stdio | Dev/testing | No network overhead |
| Local SSE | Complex local tools | Better isolation |
| Remote SSE | Production | Scalable, centrally managed |

## Tool Integration Strategy (Ordered)

1. **Adopt MCP first** — strategic/shared tools, security-sensitive tools, production remote tools
2. **Framework-native second** — prototyping only; avoid in production
3. **Add meta-tools** — start simple; standardize agent↔tool interfaces
4. **Plan migration paths** — document interfaces independent of implementation; abstraction layers between agents and tools

## Security Checklist — Tool Integration

- [ ] OAuth 2.0/2.1 for all remote tool auth
- [ ] Least-privilege permissions per tool
- [ ] Rotate API keys/access tokens regularly
- [ ] Schema validation on all tool inputs/outputs
- [ ] TLS encryption for remote tool communications
- [ ] Data minimization — pass only necessary fields
- [ ] Log all tool invocations (audit trail)
- [ ] Monitor for anomalous tool usage patterns
- [ ] Rate limiting to prevent excessive tool calls

## Protocol Selection by Organization Type

- **Enterprise** — Prioritize MCP (open standard, audit/compliance, multi-framework interop); abstraction layers for vendor flexibility
- **Startup/SMB** — MCP for core tools; framework-native acceptable for speed; migrate to MCP as scale requires
- **Government/Regulated** — MCP mandatory for auditability; OAuth 2.0/2.1 required; avoid proprietary lock-in

## Anti-Patterns to Avoid

- Using framework-native tools in production systems (lock-in risk, poor interoperability)
- Choosing AutoGen or CrewAI when AWS-native integration is a priority (both rated "Weak" on AWS integration)
- Skipping abstraction layers between agents and tools (blocks future protocol migration)
- Building without tool invocation logging (audit/compliance failure)
- Starting with complex meta-tool patterns before basic workflow patterns are stable

## Key AWS Service Recommendations

- **Amazon Bedrock Agents** — Fully managed; action groups via API schema; versioning/aliases for controlled rollouts; built-in tracing
- **Amazon Bedrock Knowledge Bases** — Domain-specific RAG for agents
- **Amazon Bedrock Guardrails** — Safety/compliance layer for Bedrock-based agents
- **Amazon Nova (Premier/Pro/Lite/Micro)** — Cost-effective FM selection within Bedrock; FinOps supervisor agent use case validated
- **AWS Lambda** — Action group execution for Bedrock Agents; serverless agent compute
- **AWS Step Functions** — Workflow orchestration for Strands Agents pipelines
- **Amazon CloudWatch + LangFuse + AgentOps** — Observability stack for multi-agent systems

## ROI / Success Metrics (From Production Cases)

- CrewAI + Bedrock: **70% faster** large code modernization execution
- CrewAI + Bedrock: **~90% reduction** in CPG back-office processing time
- Amazon Bedrock multi-agent FinOps: natural language cost queries → automated breakdowns, forecasts, optimization recommendations
- AWS Transform for .NET: fully autonomous .NET → cloud-native modernization (no human intervention)


---

<!-- Source: agentic-ai-patterns.pdf -->

## Agent Pattern Catalog

- **Basic Reasoning Agent** – Stateless single-step LLM inference; no memory/tools; use for classification, summarization, Q&A
- **Agent RAG** – Grounds LLM in external knowledge via vector/semantic search; extends memory without fine-tuning
- **Tool-Based Agent (Function Calling)** – LLM selects and invokes external APIs/functions; schema-based (OpenAPI/JSON); stateless or session-aware
- **Tool-Based Agent (Server)** – Delegates tool execution to external server runtime; enables multitool chaining, isolated execution, stateful/resource-intensive tasks
- **Computer-Use Agent** – Operates UI/desktop environments autonomously
- **Coding Agent** – Generates, executes, and explains code; combines planning + execution
- **Speech/Voice Agent** – Natural language voice interface layer over LLM reasoning
- **Workflow Orchestration Agent** – Centralized coordinator delegates to subordinate agents; predefine task sequences
- **Memory-Augmented Agent** – Injects persistent/session memory into reasoning loop via vector store or contextual summaries
- **Simulation/Test-Bed Agent** – Synthetic environment for agent evaluation and testing
- **Observer/Monitoring Agent** – Passive, noninvasive; ingests telemetry, correlates signals with LLM, triggers alerts
- **Multi-Agent Collaboration** – Peer-to-peer emergent coordination; no central coordinator; role-based or self-assigned

---

## LLM Workflow Types

- **Prompt Chaining** – Sequential LLM calls; each output feeds next step; auditable intermediate results; use for multistep reasoning, research pipelines, code gen
- **Routing** – LLM classifies intent and dispatches to specialized agent/tool/workflow; replaces static rules with semantic dispatch
- **Parallelization** – Independent subtasks run concurrently; results aggregated; use for batch processing, multi-doc summarization, diverse drafts
- **Orchestration** – Central LLM meta-agent decomposes goals, delegates to role-based worker agents; hierarchical task delegation
- **Evaluator / Reflect-Refine Loop** – Generator + separate evaluator LLM; iterates until quality threshold met; supports decoupled models (e.g., Claude generates, Mistral evaluates)

---

## Agentic Workflow Patterns (Event-Driven Analogs)

| Agentic Pattern | Traditional Analog | AWS Implementation |
|---|---|---|
| Prompt Chaining Saga | Saga Choreography | Bedrock Agent + Step Functions |
| Agent Router | Dynamic Dispatch (EventBridge rules) | Bedrock Agent + Action Groups |
| Agent Parallelization | Scatter-Gather | Step Functions Map State + Lambda + S3/SQS |
| Role-Based Orchestrator | Saga Orchestration (Step Functions) | Bedrock Supervisor Agent + Collaborator Agents |
| Evaluator Loop | Feedback Control Loop (CI/CD) | Bedrock + Lambda controller + Step Functions retry |

---

## AWS Service Recommendations

| Component | AWS Service | When to Use |
|---|---|---|
| LLM reasoning | Amazon Bedrock | Agent logic, planning, tool use |
| Tool execution | AWS Lambda, Amazon ECS, SageMaker | Host external tools for agents |
| Memory / RAG | Bedrock Knowledge Base, OpenSearch, S3 | Persistent and semantic memory |
| Multi-step orchestration | AWS Step Functions | Stateful workflows, retry, branching, timeouts |
| Event routing | Amazon EventBridge, Amazon SQS | Decoupled inter-agent messaging |
| Parallel fan-out | SNS + Lambda concurrency | Scatter-gather task distribution |
| User interface / entry | API Gateway, AppSync, SDK | Application entry points |
| Monitoring | CloudWatch, X-Ray, AWS Distro for OpenTelemetry | Observability and agent introspection |
| Context/metadata store | DynamoDB, RDS | Session-aware tool metadata |
| Security log monitoring | AWS Security Hub | CSPM + LLM-based analysis |
| Agent identification | Bedrock Agents (role-defined), AppConfig + Converse API | Boundary enforcement for external agents |

---

## Design Principles

- **Asynchronous** – Agents operate in loosely coupled, event-rich environments
- **Autonomy** – Agents act without human or external control
- **Agency** – Agents act with purpose toward specific goals
- **Composability** – Most real-world agents blend 2+ patterns (e.g., voice + tool + memory)
- **Contextual pattern selection** – Choose based on interaction surface, task complexity, latency tolerance, domain constraints
- **Cognition augmentation over static enrichment** – Replace lookup-based enrichment with semantically guided, dynamic LLM reasoning

---

## Multi-Agent: Collaboration vs. Orchestration

| Feature | Workflow Orchestration | Multi-Agent Collaboration |
|---|---|---|
| Control | Centralized coordinator | Decentralized / role-based peers |
| Interaction | Delegate and track | Negotiate, share, adapt |
| Design | Predefined task sequence | Emergent, flexible |
| Best for | Enterprise process automation | Open-ended reasoning, creative tasks |

---

## Anti-Patterns to Avoid

- Using basic reasoning agent where memory or tools are required (wrong pattern selection)
- Static routing logic (hardcoded rules) instead of LLM semantic routing for multi-domain inputs
- Single-pass generation without evaluator loop in regulated/customer-facing domains
- Tightly coupled sequential workflows where parallelization would reduce latency
- Over-relying on one agent pattern; real systems require pattern composition

---

## Implementation Checklist: Agentic Workflow Design

- [ ] Select agent pattern(s) based on task complexity and interaction surface
- [ ] Identify memory requirements (stateless vs. session vs. persistent)
- [ ] Define tool schemas (OpenAPI/JSON) for function-calling agents
- [ ] Use Step Functions for stateful multi-step orchestration with retry/fallback
- [ ] Add evaluator loop for any output requiring quality, safety, or compliance validation
- [ ] Enable observability via CloudWatch + X-Ray on all Lambda/Bedrock invocations
- [ ] Apply role-based agent boundaries using Bedrock Agents or AppConfig
- [ ] Store prompt templates externally (Parameter Store or Secrets Manager)
- [ ] Use EventBridge/SQS for decoupled inter-agent messaging
- [ ] Log intermediate results for auditability in prompt chains


---

<!-- Source: agentic-ai-security.pdf -->

## Agentic AI Security: Decision Frameworks & Best Practices Reference

## Agent Architecture Threat Model (Perceive → Reason → Act)

- **Perception layer threats:** data poisoning, prompt injection via benign-looking inputs, provenance loss
- **Reasoning layer threats:** information flooding, logic manipulation (urgency/efficiency bias), memory poisoning, multi-agent collusion/spoofing
- **Act layer threats:** tool misuse via legitimate capabilities, credential exposure, cascading failures across agent networks

## System Design Decision Frameworks

### Deterministic vs. AI Execution (1.1)
- Use coded logic for: input validation, normalization, output formatting, user communication
- Use LLM only where deterministic code cannot achieve the outcome
- Benefits of minimizing LLM scope: faster execution, lower cost, better testability, smaller threat surface
- Where LLM drives tool selection: **always use an allow-list** to prevent data exfiltration or confused-deputy attacks

### Agent Scoping: Super Agent vs. Disparate Worker (1.2)
| Factor | Super Agent | Disparate Worker |
|--------|-------------|------------------|
| Risk tolerance | Higher | Lower |
| Blast radius | Larger | Smaller |
| Access control surface | Larger | Smaller |
| Dev/entitlement complexity | Lower | Higher |
| Explainability | Lower | Higher |

### Shared Memory Architecture (1.3)
- Treat shared memory as **partially trusted**; validate/ground before acting
- Implement a **single deterministic proxy tool** as shared memory gateway
- Enforce least-privilege or read-only for all agents except designated writers
- If risk tolerance is low: **avoid shared memory entirely**

## Security Best Practices Checklist (AI-Specific)

- [ ] Threat model each agent system using OWASP LLM Top 10 + distributed systems threats
- [ ] Treat prompts as code: version-control in Git, peer review, approval gates before deploy
- [ ] Implement adaptive/risk-based authentication for high-privilege agent actions
- [ ] Review model system cards for adversarial safety evaluations before deployment
- [ ] Run security evaluation suites (fmeval, SecEval) probing for credential extraction, malicious code gen, training data leakage
- [ ] Deploy automated prompt validation (promptfoo) testing injection, jailbreak, role confusion, privilege escalation
- [ ] Deploy **Amazon Bedrock Guardrails** for input filtering and output policy enforcement
- [ ] Enable prompt logging with metrics; establish baseline injection detection rates, false positive thresholds
- [ ] Implement session isolation with cryptographically secure session IDs and timeouts
- [ ] Restrict fine-tuning data pipelines; enforce data governance before training
- [ ] Implement comprehensive observability with agent-specific trace/log coverage

## Security Best Practices Checklist (General/Infrastructure)

- [ ] Apply Zero Trust: no tool callable without explicit auth + authz
- [ ] SAST + peer code review before production
- [ ] Maintain SBOM; integrate SCA with CNAPP tooling
- [ ] Balance IAM granularity — overly complex controls cause workarounds
- [ ] Use AWS Security Reference Architecture for AI as baseline
- [ ] Apply defense-in-depth across all three agent layers
- [ ] Reduce human infrastructure access; automate operations
- [ ] Deploy edge protection with rate limiting (WAF/CloudFront) — addresses LLM10 unbounded consumption
- [ ] Continuous security posture management (GuardDuty, Security Hub, Config)
- [ ] Emergency shutdown procedures documented and tested
- [ ] Business continuity fallback for all AI-dependent critical processes
- [ ] Automated recovery within defined RTO/RPO per Well-Architected guidance

## OWASP LLM Top 10 → Control Mapping (Key Non-Obvious Controls)

| OWASP Risk | Primary AWS/Design Controls |
|------------|----------------------------|
| LLM01 Prompt Injection | Agent scoping (1.2), Bedrock Guardrails, allow-lists on tool calls, edge protection |
| LLM02 Sensitive Info Disclosure | Session isolation, shared memory proxy, Zero Trust, DLP |
| LLM03 Supply Chain | SBOM + SCA, reduce human infra access, CNAPP integration |
| LLM04 Data/Model Poisoning | Fine-tuning data pipelines, data governance, reduce human access |
| LLM05 Improper Output Handling | Secure coding standards, SAST, output validation layer |
| LLM06 Excessive Agency | Deterministic logic (1.1), agent scoping (1.2), adaptive auth, emergency shutdown |
| LLM07 System Prompt Leakage | Prompts-as-code governance, shared memory protection, access controls |
| LLM08 Vector/Embedding Weakness | Security eval suites, secure embedding handling, posture management |
| LLM09 Misinformation | Deterministic logic where possible, model system card review, output monitoring |
| LLM10 Unbounded Consumption | Rate limiting at edge, resource access controls, emergency shutdown |

## AWS Service Recommendations

- **Amazon Bedrock Guardrails** — input/output filtering, policy enforcement, anomalous behavior detection
- **Amazon Bedrock AgentCore** — session isolation via unique session IDs; encapsulates conversation history, knowledge, reasoning state
- **AWS Security Reference Architecture** — baseline multi-account security architecture for AI systems
- **Threat Composer** — accelerate/scale threat modeling for agentic systems
- **fmeval / SecEval** — model security evaluation against adversarial prompts
- **promptfoo** — automated prompt injection and jailbreak testing in CI/CD
- **AWS Audit Manager** — responsible AI compliance monitoring
- **AWS Well-Architected Tool** — validate architecture against best practices

## Anti-Patterns to Avoid

- Giving LLM unrestricted tool access (no allow-list) → confused deputy / data exfiltration
- Using AI for tasks solvable with deterministic code → unnecessary attack surface + cost
- Shared memory with multiple write-capable agents and no gateway proxy → memory poisoning cascade
- Managing prompts ad-hoc without version control → no audit trail, unreviewed changes reach prod
- Overly granular IAM that developers work around → security gaps via workarounds
- Building critical business processes on AI without staffed fallback → no continuity during incidents
- Skipping model system card review → unknown adversarial safety gaps in baseline model

## Prompt Lifecycle Governance Model

| Stage | Approach |
|-------|----------|
| PoC | Track each variation as experiment; log model version, temperature, eval results in VCS |
| Pre-prod/Prod | Prompts-as-code in YAML/JSON in repo; changes via PR with peer review + automated tests |
| Advanced | Git as auditable source of truth + prompt registry for non-technical collaboration |


---

<!-- Source: agentic-ai-serverless.pdf -->

# Serverless Agentic AI on AWS — Reference Sheet

## Named Architecture Patterns (5 Core)
- **Pattern 1: Serverless ML Inference Pipeline** — event-triggered, lightweight, SageMaker Serverless Inference; use for classification, scoring
- **Pattern 2: Agentic AI Orchestration** — Bedrock Agents + Lambda tools + Knowledge Base; use for goal-directed NL workflows
- **Pattern 3: Real-Time Edge Inference** — IoT Greengrass (on-device) + Lambda@Edge (CDN-layer); use for <100ms, offline, or regional compliance
- **Pattern 4: Multi-Stage AI Workflow** — Step Functions backbone chaining Textract → SageMaker → Bedrock; use for document pipelines, fraud, healthcare
- **Pattern 5: Grounded Agent AI Workflow** — Bedrock Agents + KB grounding + Lambda tools + guardrails; use for autonomous customer/IT/HR agents

## Orchestration Decision Framework
| Criteria | Step Functions | Bedrock Agents |
|---|---|---|
| Deterministic workflow | ✅ Ideal | ❌ Not needed |
| Unstructured user input | ❌ Rigid | ✅ Interprets/adapts |
| Fine-grained audit trail | ✅ Full state trace | ⚠️ Mitigate with invocation logging |
| Goal-directed UX | Requires explicit design | ✅ Agent infers and composes |
| Latency-sensitive | ✅ Real-time | ⚠️ Slight LLM overhead |

## Service Selection: Bedrock vs. SageMaker Serverless Inference
- **Bedrock** — FMs via API, no GPU management, generative/NL use cases, pay-per-token
- **SageMaker Serverless Inference** — custom-trained models, traditional ML, auto-scaling, no idle charges
- **Edge**: IoT Greengrass = full local inference, offline-capable; Lambda@Edge = lightweight logic + cloud API fallback, no offline

## AgentCore Components (Non-Obvious)
- **AgentCore Runtime** — managed execution env for agent logic; integrates with Lambda/ECS; replaces custom orchestration
- **AgentCore Memory** — persistent context across invocations; ephemeral + long-term modes; sync to DynamoDB/S3 for compliance
- **AgentCore Gateway** — MCP-based managed connectors to AWS services + external APIs; eliminates custom integration code
- **Built-in tools** — code execution, web browsing within AgentCore environment

## IaC Tool Selection Matrix
| Tool | Best For |
|---|---|
| CloudFormation | Regulated environments, audit trails, fine-grained control |
| AWS CDK | Dev teams, dynamic infra generation, rapid iteration |
| AWS SAM | Lambda/API GW/Bedrock-focused, small-mid projects |
| Terraform | Multi-cloud, existing Terraform investment, GitOps orgs |

## Security & Governance Checklist
- [ ] Least-privilege IAM per Lambda function, agent, and Step Functions step
- [ ] Scope Bedrock agent tools to only required Lambda functions
- [ ] Pre-processing Lambda for prompt injection detection (regex on "ignore instructions", "override", "disable filter")
- [ ] Post-inference Lambda for output schema validation + banned phrase checks
- [ ] Encrypt prompt data, agent memory, logs, model outputs with AWS KMS
- [ ] CloudTrail for all API calls, agent invocations, role assumptions
- [ ] AWS Config for drift detection; Audit Manager for ISO/SOC/NIST/HIPAA mapping
- [ ] Amazon Macie for PII detection in S3/logs
- [ ] Data residency: deploy Bedrock + S3 KB in same Region; enforce via SCP
- [ ] Version-control agent configs (tools, instructions, KB URIs)

## Prompt & Agent Lifecycle Management (Critical Non-Obvious Practices)
- Version-control prompts as code (e.g., `/prompts/agent-x/v1/`)
- Use prompt templates with variable injection — avoid hardcoded duplication
- Establish shadow mode for new prompts/models before production rollout
- Set confidence thresholds + fallback routing (human escalation or static FAQ)
- Store golden test cases for regression testing after model upgrades
- Use model abstraction layers to decouple business logic from specific FM versions
- Validate responses against policy rules via post-inference Lambda for high-stakes domains

## Testing Checklist for Serverless AI
- [ ] Unit tests — Lambda transformation logic, prompt construction
- [ ] Prompt regression tests — golden input/output pairs, detect drift after model upgrades
- [ ] Agent tool invocation tests — correct tool selected, correct parameters passed
- [ ] Workflow integration tests — full Step Functions flow, retry/timeout handling
- [ ] Schema/contract tests — validate LLM output structure with jsonschema/Pydantic
- [ ] Security/boundary tests — prompt injection attempts, RBAC enforcement, least privilege
- [ ] HITL evaluations — grounding accuracy, tone, hallucination flagging (regulated domains)
- [ ] Latency/cost simulation — Nova Micro vs. Nova Premier for same task; inform tiered routing

## Observability Metrics to Monitor
- Token usage (input + output) — controls cost, detects prompt bloat
- Inference latency per model — detects Bedrock/SageMaker slowdowns
- Hallucination + fallback rate — grounding effectiveness
- Agent tool selection rate + invalid invocations — intent/action misalignment
- Knowledge base hit/miss + grounding relevance score — RAG pipeline health
- Step Functions failures, retries, timeouts — orchestration issues
- IAM role usage per agent/tool — least-privilege traceability
- Inference cost per user/session — FinOps + tiered routing decisions

## Cost Optimization Strategies
- **Tiered model routing**: Nova Micro for simple/FAQ prompts → escalate to Claude Sonnet/Nova Premier only on low confidence
- **Prompt trimming**: enforce max token limits, concise phrasing, avoid verbose completions
- **RAG scope control**: metadata filters + Top-K ranking; inject only relevant chunks
- **Batch inference**: group sentiment/summarization calls into single Bedrock invocation
- **Tool call caching**: DynamoDB TTL cache for repeated agent data fetches
- **Async patterns**: SQS + EventBridge for slow-model responses; avoid blocking Lambda compute
- **Step Functions efficiency**: group related logic into Lambda units; avoid atomic state explosion
- **Cost allocation tags**: tag Bedrock calls by Project/Team for FinOps visibility

## Anti-Patterns to Avoid
- Hardcoded prompt logic without versioning — causes silent behavioral drift
- Monolithic Step Functions with atomic micro-states — inflates execution duration costs
- Unbounded RAG knowledge base retrieval — balloons context window and cost
- Agents with over-broad tool permissions — violates least privilege, enables misuse
- Single-region Bedrock + cross-region S3 — violates data residency, adds latency cost
- No confidence threshold/fallback — ungrounded LLM responses reach users unchecked
- Manual IAM/prompt changes outside CI/CD — causes environment drift, audit gaps
- Blocking synchronous patterns waiting on LLM responses — wastes Lambda execution time

## CI/CD Pipeline Stages for Serverless AI
1. Code/prompt commit → Git
2. Build + lint (ESLint, Black, yamllint, prompt validators)
3. Unit tests + prompt regression (pytest, promptfoo)
4. IaC validation (`cdk synth`, `cfn-lint`)
5. Integration test in staging (CodeBuild + mocked agents)
6. Manual/auto approval gate (cost impact review, prompt change checklist)
7. Deploy to production (CodeDeploy + CDK + SAM CLI)
8. Post-deployment smoke test (CloudWatch Synthetics)
9. Monitor: dashboards, cost alerts, token usage, X-Ray traces


---

<!-- Source: aws-caf-for-ai.pdf -->

# AWS CAF-AI Reference Sheet

## AI Transformation Journey: 4-Stage Adoption Cycle
- **Envision**: Identify/prioritize AI opportunities; work backwards from business outcomes to data requirements; assign senior stakeholders
- **Align**: Surface cross-org dependencies; build AI readiness strategy; drive change management
- **Launch**: POC → production pilots; prioritize high-impact, AI-differentiated use cases; learn before scaling
- **Scale**: Expand pilots to full production; grow business reach, not just technical capacity

## AI Transformation Domains (4)
- **Technology**: Establish AI/ML platform capability
- **Process**: Digitize, automate, optimize via AI
- **Organization**: Orchestrate teams to deliver AI-driven customer value
- **Product**: Reimagine business models with AI-native value propositions

## Foundational Capability Perspectives (6)
| Perspective | Key New/Enriched Capabilities |
|---|---|
| Business | Strategy Mgmt, Product Mgmt, Portfolio Mgmt, Innovation Mgmt, **New: GenAI** |
| People | **New: ML Fluency**, Workforce Transformation, Org Alignment, Culture Evolution |
| Governance | CFM for AI, Data Curation, Risk Mgmt, **New: Responsible AI** |
| Platform | Platform Architecture, MLOps/AI Lifecycle, Data Architecture, CI/CD |
| Security | Vulnerability Mgmt, Security Governance, Security Assurance, Threat Detection |
| Operations | Incident/Problem Mgmt, Performance & Capacity |

## GenAI Decision Framework: Build vs. Fine-tune vs. Use
- **Build from scratch**: Only if domain-specific general system is core differentiator; requires heavy data investment
- **Fine-tune pre-trained FM**: Default choice; capitalizes on emergent reasoning; use instruction tuning + few-shot learning
- **Use FM as-is**: Fastest path; validate vendor's RAI practices; check data leakage/hallucination risks

## Platform Architecture: 3-Layer Design
1. **Compute Layer**: Use purpose-built hardware (EC2 Trn1/Trainium for training, Inf2/Inferentia for inference); GPU/CPU only as fallback
2. **ML/AI Service Layer**: Separate ML dev services (custom model training) from AI consumption services (pre-built FMs)
3. **Consumption Layer**: Dashboards, RAG applications, prompt engineering interfaces

## Data Architecture Patterns
- **Inside-Out**: Aggregate in data lake → move subset to specialized stores (search, graph)
- **Outside-In**: Start in app-specific stores → centralize to data lake for analytics
- **Around the Perimeter**: Move between specialized stores (e.g., relational → NoSQL for reporting)
- Prefer zero-ETL over traditional ETL; treat data as a product with ownership and discoverability

## Security Checklist: 3-Component Framework (Input / Model / Output)
**Input**
- [ ] Input validation to separate data from instructions
- [ ] Least-privilege LLM access; block system commands/executables
- [ ] Continuous monitoring for distribution/model drift via data poisoning
- [ ] Data classification alignment (no confidential data to public AI endpoints)

**Model**
- [ ] Threat modeling specific to AI system
- [ ] Author → Approver → Publisher release governance
- [ ] Fail-closed failure modes to prevent data exposure
- [ ] Review third-party library vulnerabilities in commercial FMs

**Output**
- [ ] Sanitize outputs before consumption (prevent XSS, remote execution)
- [ ] Log responses to WORM storage for compliance
- [ ] Audit mechanisms for sensitive data inference/recreation
- [ ] Right-to-erasure mechanisms for regulated data

## AI-Specific Vulnerability Anti-Patterns
- **Prompt injection**: Data and instructions interlaced → validate and segregate
- **Data poisoning**: Adversarial inputs shift model behavior over time
- **Model inversion/data leakage**: Long-term inference interaction reveals training data
- **Hidden feedback loops**: Unintended data recycled into training
- **Model drift**: Concept/data drift degrades production accuracy silently
- **Analysis paralysis**: Over-evaluating build/buy decisions wastes scarce AI talent

## MLOps Maturity Indicators
- Centralized artifact repos with model + data lineage tracking
- Automated retraining triggers (drift thresholds, new data arrival)
- Automated validation → rollback if metrics breach thresholds
- MLOps maturity assessable via AWS Partner assessment

## Cost Management Framework (AI Lifecycle Cost Phases)
| Phase | Cost Pattern | Mitigation |
|---|---|---|
| Data prep | High if data unready | Reuse existing lake; zero-ETL |
| POC | Low–moderate (spikes for large model training) | Use Trainium; time-box experiments |
| MVP | High (generalization, edge-case data) | Fine-tune FM vs. train from scratch |
| Inference | Volume-dependent | Use Inferentia; monitor drift to avoid unnecessary retraining |
- Tag all AI resources for cost visibility; connect AI metrics to business value (e.g., precision → revenue impact)

## Responsible AI Governance Checklist
- [ ] AI governance board with Legal, HR, D&I, Compliance, Comms representation
- [ ] Algorithmic fairness + bias detection embedded in lifecycle
- [ ] Explainability by design where possible
- [ ] Privacy Impact Assessments (PIA) for regulated data (GDPR, CCPA, COPPA)
- [ ] Address hallucinations, copyright, jailbreaks for any FM usage
- [ ] Vendor RAI posture reviewed before adopting commercial FMs

## ROI / Success Metric Framework
- Map ML metrics → business proxies (e.g., recall/precision of fraud classifier → $ saved)
- Define tangible (short-term, measurable) AND aspirational (long-term) KPIs per initiative
- Calculate incremental ML metric improvement value to guide optimization spend
- Portfolio layers: each layer must deliver standalone business value, not just enable next layer
- AI flywheel: better data → better model → more customers → more data (track flywheel velocity)

## Key AWS Service Recommendations
| Use Case | Service |
|---|---|
| Model training cost reduction | EC2 Trn1 (Trainium) |
| Inference cost reduction | EC2 Inf2 (Inferentia2) |
| FM consumption/fine-tuning | Amazon Bedrock (Titan FMs) |
| Data governance/sharing | AWS DataZone, Redshift, CleanRooms |
| Model cards/lineage | SageMaker AI Model Cards |
| API rate-limiting for models | Amazon API Gateway |
| Self-service AI environment provisioning | Service Catalog (catalogs/portfolios/products) |
| MLOps pipeline automation | SageMaker Pipelines |


---

<!-- Source: bedrock-agentcore-dg.pdf -->

## Amazon Bedrock AgentCore – Actionable Reference Sheet

## Service Component Selection Matrix

| Need | Use AgentCore Component |
|---|---|
| Deploy/host agent code serverlessly | Runtime |
| Multi-turn + cross-session memory | Memory |
| Execute code securely in sandbox | Code Interpreter |
| Web scraping / browser automation | Browser |
| Expose APIs/Lambda as agent tools | Gateway |
| Agent identity + OAuth/API key mgmt | Identity |
| Trace, debug, monitor agents | Observability |

## AgentCore Runtime – Key Design Principles

- Each session runs in a **dedicated microVM** (isolated CPU/memory/filesystem)
- Session max lifetime: **8 hours**; idle timeout: **15 minutes**
- After termination, microVM memory is **sanitized** — no cross-session leakage
- Session state is **ephemeral** — use AgentCore Memory for durability
- Supports **100MB payloads** (text, images, audio, video)
- Billing pauses during I/O wait (LLM response wait) — CPU-active billing only
- **DEFAULT endpoint** auto-created; points to latest version automatically
- Custom endpoints (dev/test/prod) via `CreateAgentRuntimeEndpoint`
- Versions are **immutable snapshots**; each config update creates new version

## Supported Frameworks & Models

- **Frameworks:** LangGraph, CrewAI, Strands Agents, Google ADK, OpenAI Agents SDK, Microsoft AutoGen
- **Models:** Amazon Bedrock, Anthropic Claude, Google Gemini, OpenAI
- **Protocol:** MCP (Model Context Protocol) natively supported

## Authentication Patterns

### Inbound Auth (who can invoke your agent)
- **AWS IAM SigV4** — for AWS-native callers
- **OAuth 2.0** — integrate with Cognito, Okta, Microsoft Entra ID; pass bearer token in Authorization header

### Outbound Auth (what your agent can call)
- **User-delegated** — acts on behalf of end user credentials
- **Autonomous** — service-level credentials (OAuth or API key)
- Supported targets: Slack, Zoom, GitHub, custom APIs, AWS services

## Code Interpreter – Network Mode Decision

| Mode | Use When |
|---|---|
| SANDBOX | S3 access needed; no public internet; maximum security |
| PUBLIC | External APIs/services required |

- System ARN (no setup): `aws.codeinterpreter.v1`
- Custom ARN: configure execution role + network mode
- Session TTL retention: **30 days**; default timeout: **15 min** (configurable to 8 hrs)
- Supported languages: Python, JavaScript, TypeScript

## Code Interpreter IAM Trust Policy (Required)

```json
{"Principal": {"Service": "bedrock-agentcore.amazonaws.com"}, "Action": "sts:AssumeRole"}
```
- S3 permissions needed: `s3:PutObject`, `s3:GetObject`

## Browser Tool – Architecture Patterns

- Two connection types per session:
  - **Automation endpoint** (WebSocket/CDP) — Playwright, Nova Act, browser-use
  - **Live View stream** (HTTPS) — real-time human observation/intervention
- System ARN (no setup): `aws.browser.v1`
- Session recording to S3 requires execution role with `s3:PutObject`, `s3:ListMultipartUploadParts`, `s3:AbortMultipartUpload`
- Max concurrent sessions: **500**
- Network mode: **PUBLIC only** (no VPC support)

## Memory – Short-term vs Long-term

| Type | Scope | Use For |
|---|---|---|
| Short-term | Single session | Multi-turn conversation context |
| Long-term | Cross-session, cross-agent | Persistent user facts, shared agent knowledge |

## Observability Metrics to Track (Key for ROI Proposals)

**Runtime metrics:** token usage, latency, session duration, error rates
**Memory metrics:** memory retrieval latency, hit/miss rates
**Gateway metrics:** tool invocation latency, error rates
**Tool metrics:** session count, execution time, failure rates

- Uses **OpenTelemetry-compatible** telemetry
- View in **CloudWatch generative AI observability** dashboard
- Audit via **CloudTrail** for Gateway API calls

## Endpoint Lifecycle States (Runtime)

`CREATING` → `READY` | `CREATE_FAILED`
`UPDATING` → `READY` | `UPDATE_FAILED`
- Updates require no downtime; rollback via endpoint re-pointing

## Anti-Patterns to Avoid

- ❌ Using session state for long-term data durability (use Memory instead)
- ❌ Hardcoding credentials in agent code (use Identity/token vault)
- ❌ Reusing same `runtimeSessionId` after termination expecting state persistence
- ❌ Running Code Interpreter in PUBLIC mode when only S3 access needed
- ❌ Not stopping sessions after use — incurs charges and consumes quota
- ❌ Deleting Code Interpreter with active sessions (stop all sessions first)

## Key Quotas (Proposal Sizing)

- Runtime session max: **8 hours**
- Runtime idle timeout: **15 minutes**
- Payload size: **100MB**
- Browser max sessions: **500 concurrent**
- Session data TTL: **30 days**

## Security Checklist

- [ ] Execution role uses least-privilege IAM with `bedrock-agentcore.amazonaws.com` trust
- [ ] Inbound auth configured (SigV4 or OAuth) — no unauthenticated invocations
- [ ] Outbound credentials stored in Identity token vault (not in code/logs)
- [ ] Code Interpreter in SANDBOX mode unless public internet required
- [ ] Browser session recording enabled + stored in account-owned S3
- [ ] Customer-managed KMS key configured for Identity data encryption
- [ ] Cross-service confused deputy prevention enabled via `aws:SourceArn` conditions


---

<!-- Source: data-perimeter-for-amazon-bedrock.pdf -->

## Data Perimeter for Amazon Bedrock — Reference Sheet

## Three-Perimeter Framework

| Perimeter | Control Objective | Applied On | Primary Mechanism |
|---|---|---|---|
| Identity | Only trusted identities access my resources | Resources | Resource-based policies, SCPs |
| Resource | My identities access only trusted resources | Identities | SCPs, IAM policies |
| Network | Access only from/to expected networks | Network | VPC endpoint policies |

---

## Implementation Sequence (Six Building Blocks)

1. **Assess** — Inventory FMs, custom models, knowledge bases; map data flows
2. **Control model access** — SCPs with `bedrock:InvokeModel` + `aws:ResourceOrgID`
3. **Protect AI data sources** — Resource policies on S3/OpenSearch with `aws:PrincipalOrgID`
4. **Private connectivity** — VPC endpoints for all Bedrock API traffic
5. **Monitor** — CloudTrail for Bedrock API calls; alerts on cross-account and network anomalies
6. **Test** — Validate training pipelines, knowledge base updates, inference apps

---

## Key Policy Patterns

### Identity Perimeter
- **Org boundary (SCP):** Deny `bedrock:*` where `aws:PrincipalOrgID != org-id` + Null check
- **Training data (S3 bucket policy):** Deny `s3:*` where `aws:PrincipalOrgID != org-id`; deny `s3:PutObject` without `aws:kms` encryption
- **KMS key policies:** Restrict decrypt to Bedrock service + source account/ARN
- **Lambda resource policies:** Restrict invocation to `bedrock.amazonaws.com` with `aws:SourceArn` scoped to agents

### Resource Perimeter
- **Model access (IAM):** Allow specific `bedrock:modelId` values + restrict to approved `aws:RequestedRegion`
- **Path-based env separation:** `/production/*` roles → Claude Sonnet; `/development/*` roles → Claude Haiku (immutable, CloudTrail-visible)
- **Cross-service (IAM):** Deny `s3:*` where `s3:ResourceOrgID != org-id`; deny unencrypted uploads
- **ABAC tags:** `aws:PrincipalTag/DataClearance` must match `s3:ExistingObjectTag/DataClassification`

### Network Perimeter
- **VPC enforcement (SCP):** Deny `bedrock:InvokeModel` where `aws:SourceVpce` is null
- **Regional restriction (SCP):** Deny `bedrock:*` where `aws:RequestedRegion` not in approved list
- **Data residency:** Tag-based (`DataResidency=EU`) → restrict to `eu-west-1`, `eu-central-1` only
- **Knowledge base:** Require `aws:SourceVpce` on OpenSearch domain and S3 vector store policies

---

## Confused Deputy Protection (Required Pattern)
- Always include **both** `aws:SourceAccount` AND `aws:SourceArn` in service role trust policies
- Applies to: Bedrock Agents role, Lambda execution roles, any cross-service integration

---

## ABAC Tag Schema

```json
{
  "DataClassification": ["Public","Internal","Confidential","Restricted"],
  "Purpose": ["Training","Inference","KnowledgeBase","Monitoring"],
  "Environment": ["Development","Staging","Production"],
  "DataResidency": ["US","EU","..."],
  "CostCenter": ["BusinessUnit"]
}
```
- S3 bucket policies = Identity perimeter (who accesses bucket)
- IAM policies = Resource perimeter (what tagged principals can access)
- Both must allow for access to succeed

---

## Security Group / Network Segmentation
- Dedicated subnets tagged `Purpose=BedrockAIWorkloads` (e.g., `10.0.10.0/24`, `10.0.11.0/24`)
- AI workload SG: **no inbound**, egress only port 443 to VPC endpoint SG
- VPC endpoint SG: inbound 443 from AI workload SG only
- NACLs: allow egress 443 + ephemeral 1024-65535 to VPC CIDR; implicit deny all else

---

## Monitoring — Key Events to Alert On
- `AccessDenied` with `PrincipalOrgID` / `ResourceOrgID` conditions → org boundary violation
- KMS decrypt failures → encryption perimeter breach
- S3 PutObject/GetObject denials → exfiltration attempt
- Resource policy changes → perimeter weakening
- VPC Flow Logs queries: high-volume traffic to Bedrock endpoints; AI subnet connections to non-RFC1918 IPs
- CloudWatch alarm threshold: `UnauthorizedAPICallsCount >= 1` → SNS alert

---

## Anti-Patterns to Avoid
- Omitting the `Null` check on `aws:PrincipalOrgID` (allows bypass when key is absent)
- Missing `aws:SourceArn` in service trust policies (incomplete confused deputy protection)
- Allowing `bedrock:InvokeModel` without restricting `bedrock:modelId` (unrestricted model access)
- No VPC endpoint enforcement → prompts/responses traverse public internet
- Cross-region replication of training data without explicit `PreventCrossRegionReplication` policy
- Applying SCPs only at OU level, not root (gaps in coverage)
- Testing identity controls directly in production

---

## Best Practices Checklist
- [ ] SCPs applied at **root OU** for org-wide coverage
- [ ] Test all policies in non-production first
- [ ] Document exceptions; implement via explicit allow, not by loosening org boundary
- [ ] Pin to specific model versions in production
- [ ] Enable model invocation logging with KMS encryption
- [ ] AWS Config Rules for continuous compliance monitoring
- [ ] CloudTrail enabled on all accounts
- [ ] Monthly review of resource access patterns
- [ ] Adversarial prompt testing for guardrails before production
- [ ] Document emergency model access revocation procedures

---

## Model Access by Environment

| Role Path | Allowed Model | Streaming |
|---|---|---|
| `/production/*` | Claude 3 Sonnet | Yes |
| `/development/*` | Claude 3 Haiku | No |
| Lambda (`bedrock-*` prefix) | Titan Text Express | No |


---

<!-- Source: gen-ai-inference-architecture-and-best-practices-on-aws.pdf -->

## AWS Inference Service Selection Matrix

### Service Decision Criteria
- **Amazon Bedrock**: Zero infra management, token/capacity-unit pricing, off-the-shelf or custom-imported FMs, auto-scaling built-in
- **Amazon SageMaker AI**: Managed instances, instance-based pricing, any framework (TF/PyTorch/HF/custom), configurable scaling policies
- **Amazon SageMaker HyperPod**: Large-scale distributed inference, EKS orchestration, reuse training compute, KEDA+Karpenter autoscaling
- **Self-managed (EC2/EKS/ECS)**: Full control, existing capacity reuse, any architecture, manual scaling configuration

### When to Use Each
| Need | Service |
|------|---------|
| Minimize ops burden | Bedrock |
| Control instance type + engine | SageMaker AI |
| Shared train/inference cluster | HyperPod |
| Custom OS/network/software stack | EC2/EKS/ECS |

---

## Model Optimization Techniques
- **Pruning**: Reduce model size by removing low-weight parameters
- **Quantization**: FP16 → FP8 → INT4 to reduce memory footprint
- **Model compilation**: Hardware-specific compilation (Neuron for Trainium/Inferentia)
- **Speculative decoding**: Use draft model to accelerate token generation
- **Artifact storage formats**: Safetensors, GGUF, ONNX, NeMo, NEFF, HuggingFace

---

## System-Level Performance Optimizations
- **Routing strategies**:
  - Round-robin: even load distribution
  - Session-aware: preserves KV cache locality for multi-turn
  - Latency-aware: routes to least-loaded instance
- **Prefix caching**: Avoid recomputing identical prompt prefixes (vLLM PagedAttention, TGI, SGLang, Llama.cpp)
- **Chunked prefill**: Split large context inputs to prevent GPU stall during prefill
- **Continuous batching**: Dynamically groups requests to maximize throughput
- **Batch size tuning**: Small = low latency; large = high throughput
- **Sequence size tuning**: Cap max sequence length to match actual workload needs

---

## Instance Right-Sizing Guidance
- Inference is **memory-bound** (unlike training which is compute-bound)
- Key metrics: TTFT (time-to-first-token), concurrent sessions, queue depth
- Scale on: CloudWatch invocation rates, concurrent requests, engine-specific metrics
- Use Karpenter (EKS) or ASGs (EC2) for node-level scaling; KEDA for pod-level

---

## Security Checklist (Pre-Deployment)
- [ ] Input validation to reject adversarial prompts
- [ ] Output filtering for harmful/biased content
- [ ] PII sanitization pipeline
- [ ] API key auth with short TTL + rotation
- [ ] IAM identity-based auth with scoped policies (invoke, batch, embeddings)
- [ ] Network isolation: internal ALB inside VPC, security groups, NACLs
- [ ] CloudFront + AWS WAF for public endpoints (DDoS protection)
- [ ] SSL/TLS enforced on all request payloads
- [ ] Amazon Bedrock Guardrails configured for content policies

---

## Responsible AI (RAI) Checklist

### Pre-Inference
- [ ] Model registry with lineage, versions, artifacts
- [ ] Evaluation report: accuracy, fairness scores, error distributions
- [ ] Human-in-the-loop + A/B testing for real-world validation
- [ ] Model card: architecture, training methodology, intended/excluded use cases
- [ ] Formal deployment approval workflow with stakeholder sign-offs
- [ ] Rate limits configured to prevent resource abuse

### Post-Deployment
- [ ] SageMaker Model Monitor: data/concept drift detection
- [ ] SageMaker Clarify: bias detection
- [ ] SageMaker Debugger: real-time performance tracking
- [ ] Tagging by use case, business domain, compliance, cost center
- [ ] Incident response runbook with defined roles and escalation paths
- [ ] User feedback collection for hallucination/bias early warning

---

## Inference Stack Architecture Components
- **End-user layer**: Auth (tokens/keys), throttling, queuing — tools: LiteLLM, Portkey, Kong AI Gateway
- **Inference frontend**: Request batching, intelligent routing, queue management, metrics — tools: NVIDIA Triton, NVIDIA Dynamo, DJL, Ray Serve, TGI
- **Inference backend**: Memory mgmt, model loading, computation batching — tools: vLLM, TensorRT-LLM, ONNX Runtime, SGLang
- **Protocol**: gRPC between frontend↔backend; HTTPS for client-facing APIs

---

## Training vs. Inference: Key Differences (Non-Obvious)
- Inference is **memory-bound**; training is compute-bound
- Inference requires **checkpoint loading speed** for fast scale-out; training needs checkpoint *write* speed
- Inference exposes **public endpoints** requiring tenant isolation, API key mgmt, traffic encryption
- Inference costs are **variable/usage-driven** with over-provisioning risk; training costs are capped

---

## Anti-Patterns to Avoid
- Skipping RAI review before production deployment
- Exposing API keys in client-side code
- Using long-lived API keys without rotation
- Fixed max sequence length larger than workload requires (wastes memory)
- Single routing strategy regardless of session state (breaks KV cache locality)
- No prefix caching on applications with repetitive system prompts
- Ignoring engine-specific metrics for autoscaling (using only CPU/memory)


---

<!-- Source: gen-ai-lifecycle-operational-excellence.pdf -->

## GLOE Framework: 3-Stage Lifecycle

### Stages & Key Activities
- **Stage 1 – Development (PoC & Experimentation)**
  - Validate business value, data readiness, technical feasibility
  - Model selection, prompt engineering, context engineering
  - Define evaluation dataset; human labeling; LLM-as-a-judge
  - Foundational security: threat modeling, access controls, supply chain
  - Exit: go/no-go decision backed by evidence metrics

- **Stage 2 – Preproduction (Validation & Staging)**
  - Decompose monoliths → microservices; establish AI gateway
  - Formalize versioning of prompts, code, eval datasets, model configs
  - Automate CI/CD pipeline with eval quality gates
  - Multi-layered testing: unit → integration → E2E → offline eval → online eval → HITL
  - Red teaming against OWASP Top 10 LLM risks
  - Design feedback collection pipeline before production

- **Stage 3 – Production (Continuous Operations)**
  - Validate ROI against OGSM metrics
  - Monitor performance, detect drift, run shadow tests
  - Iterative deployment with canary/rollback strategies
  - Governance, cost tagging, flexible scaling, audit trails

---

## AI Approach Selection Framework
1. **Start with prompt engineering** — general knowledge tasks, summarization, classification; fastest to iterate
2. **Add RAG** — when factual grounding on proprietary/current docs is required; validate retrieval pipeline, embedding model, chunking, vector store
3. **Add Agentic AI** — when tasks require multi-step reasoning and external tool use; validate API reliability, latency, and security
4. **Fine-tune last** — only when prompt/RAG approaches are exhausted; highest cost and complexity

---

## OGSM ROI Framework (Business Value Mapping)
| Level | Example |
|---|---|
| Objective (why) | Improve customer support efficiency |
| Goal (what) | Reduce handle time 30% |
| Strategy (how) | AI-driven email summarization |
| Measures (track) | Hallucination rate, answer relevancy, latency, CSAT |

- **Model-level metrics:** hallucination rate, answer relevancy, context precision, ROUGE/BERTScore, toxicity
- **System-level metrics:** latency, token usage/cost, first-contact resolution, task completion rate
- Disconnect between engineering metrics and business KPIs = top failure point

---

## Data Readiness Checklist
- [ ] Use synthetic/anonymized data by default; get legal/security sign-off before using real PII
- [ ] Catalog all data sources; document lineage
- [ ] Curate evaluation dataset (replaces training data curation for PoC)
- [ ] SME-validated ground truth; high factual accuracy
- [ ] Confirm data currency; establish refresh cycles and version control
- [ ] For RAG: validate multi-modal completeness and cross-modal consistency
- [ ] Confirm business context alignment (e.g., multi-turn for chatbots, hierarchies for docs)

---

## Architectural Patterns & Microservices Catalog

### Recommended Microservices
- **Data ingestion & processing service** — chunking, embedding, ETL; reusable across apps
- **Model abstraction service (AI gateway)** — unified LLM interface; enables model swaps without code changes
- **Orchestration service** — workflow conductor; use Strands Agents, LangChain, or custom
- **Memory as a Service (MaaS)** — shared short/long-term memory across agents (Amazon Bedrock AgentCore)
- **Gateway service** — secure tool connectivity with semantic search, unified auth (Amazon Bedrock AgentCore Gateway)
- **Feedback & logging service** — centralized explicit/implicit signal collection

### AI Gateway Capabilities (When to Deploy)
- Unified auth (OAuth); centralized API key management
- Dynamic load balancing across Regions (RPM/TPM limit mitigation)
- Spillover routing: PTU → pay-as-you-go on capacity breach
- Semantic/complexity-based routing; rule-based time routing
- Token-based rate limiting and cost chargebacks
- Centralized guardrails via policy-as-code (OPA, Bedrock Guardrails)
- Full audit log: who, which model, prompt, response, cost, guardrails triggered

---

## Anti-Patterns to Avoid
- Treating PoC as a technical demo vs. a rigorous validation experiment
- Continuing prompt/model experimentation in preproduction (should be locked in preproduction)
- AI monolith — single application handling all steps; brittle, hard to test
- Using most powerful model for every task — use tiered chain of models instead
- Missing observability in PoC — impossible to debug non-determinism without traces
- No feedback loop architecture — quality degrades without automated continuous improvement
- Absent guardrails/governance in PoC stage — causes production redevelopment
- Skipping cross-functional team involvement until late stage — causes tech stack misalignment

---

## Multi-Layered Testing Framework
| Layer | Type | Key Practice |
|---|---|---|
| Foundational | Unit | Mock LLM calls; high logic coverage; edge cases; CI/CD integrated |
| Foundational | Integration | Test on cloud env, not local; contract testing (Pact); data pipeline integrity |
| Foundational | End-to-End | Verify workflow completion + structural correctness; not exact-match assertions |
| Quality | Offline Eval | LLM-as-a-judge; version-controlled eval dataset; CI/CD quality gate (fail on score drop) |
| Quality | Online Eval | A/B testing (prompt/model variants); canary releases (5% traffic → gradual ramp) |
| Quality | Human-in-Loop | Thumbs up/down, star ratings, copy actions, rephrased queries → new test cases |

---

## Security & Guardrails Checklist

### Input Guardrails
- [ ] Prompt injection detection (direct, indirect, jailbreak)
- [ ] PII scanning before LLM processing
- [ ] Denied topic filtering per business context

### Output Guardrails
- [ ] Harmful content filtering (hate, violence — configurable thresholds)
- [ ] Contextual grounding check (RAG: response vs. source docs)
- [ ] PII masking on output

### Red Teaming (OWASP LLM Top 10 Priority)
- [ ] LLM01: Prompt injection (direct, indirect, jailbreak)
- [ ] LLM02: Sensitive information disclosure
- [ ] LLM04: Data/model poisoning (RAG knowledge base injection)
- [ ] LLM07: System prompt extraction
- Automate with Promptfoo; integrate into CI/CD pipeline

### Governance
- [ ] RBAC integrated with enterprise identity provider
- [ ] Immutable audit trail: all prompts, responses, tool calls, agent actions
- [ ] Data governance: GDPR/HIPAA-compliant ingestion, retention, deletion policies
- [ ] AI gateway enforces data sovereignty by routing to compliant AWS Regions

---

## Observability: Three Pillars
- **Unified metrics/logs/traces** — include full prompt+response payloads, token counts, tool call params
- **End-to-end tracing** — use MLflow Tracing, Langfuse, or OpenTelemetry; essential for multi-step agent debugging
- **Performance/cost/quality dashboards** — latency, error rates, cost per request, token/user, quality score trends

---

## Versioned Artifact Stack (Single App Version = All of These)
- Git commit hash (application code)
- Prompt version + model config (temp, top_p, top_k)
- Evaluation dataset version
- Infrastructure/environment config (IaC templates)

---

## Feedback Loop Architecture
1. User interacts → explicit (thumbs, ratings, comments) + implicit (copy, rephrase, abandon) signals
2. Log all signals tied to unique trace ID
3. Aggregate → analyze trends → triage failures → add to versioned eval dataset
4. Re-evaluate against updated dataset → deploy improved version
5. For advanced improvement: use preference data for RLHF fine-tuning

---

## Key AWS Service Recommendations
| Service | Use When |
|---|---|
| Amazon Bedrock | Primary FM access; guardrails, agents, knowledge bases |
| Amazon Bedrock Guardrails | Centralized input/output controls; PII


---

<!-- Source: generative-ai-application-builder-on-aws.pdf -->

## Use Case Selection Framework

### When to Use Each Deployment Type
- **Text use case**: Conversational search, chatbots, text generation/summarization, RAG over enterprise data
- **Bedrock Agent use case**: Invoke *pre-existing* Bedrock Agents; quick deployment, limited config control; memory up to 30 days
- **Agent Builder**: Custom agent dev; full control over prompts, models, MCP tools, memory; production deployments on AgentCore
- **Workflow Builder**: Multi-step tasks requiring 2+ specialized domains; supervisor delegates to Agent Builder agents via "Agents as Tools" pattern
- **MCP Server**: Expose Lambda functions, REST APIs, or external MCP endpoints as standardized tools

### Agent Builder vs Bedrock Agent — Decision Triggers
- Need full prompt/model/tool control → **Agent Builder**
- Have existing Bedrock Agent with Agent ID + Alias ID → **Bedrock Agent use case**
- Need >30-day cross-session memory → **Agent Builder** (AgentCore Memory)
- Multi-domain orchestration → **Workflow Builder** (requires ≥1 Agent Builder agent)

---

## Named Patterns

- **Agents as Tools**: Workflow Builder registers each Agent Builder agent as a callable tool; supervisor autonomously selects agents
- **RAG with RBAC**: Amazon Kendra + Cognito group mapping for role-scoped document retrieval
- **LangChain Orchestrator**: Lambda-based orchestration layer; extensible via custom connectors
- **Async WebSocket via SQS**: API Gateway → SQS → Lambda → WebSocket post-back (supports long-running inference)

---

## Architecture Best Practices

- Deploy 2-AZ VPC minimum; NAT Gateways in each public subnet; Lambda in private subnets
- Use inference profiles (e.g., `us.anthropic.claude-3-haiku-20240307-v1:0`) for cross-region burst resilience
- Provisioned Throughput only for production workloads needing consistent latency
- CloudFront + S3 for UI delivery; WAF web ACL on all APIs
- Custom Lambda authorizer returns IAM policy based on Cognito group membership
- Cognito JWT expiry: 5 minutes (ID + access tokens); review for high-security use cases

---

## Security Checklist

- [ ] Enable AWS CloudTrail in the deployment account
- [ ] Configure API Gateway throttling per expected transaction volume
- [ ] Enable CloudFormation drift detection with alarms
- [ ] Replace AWS-managed KMS keys with customer-managed keys if required
- [ ] Enable Amazon GuardDuty Malware Protection on S3 multimodal upload bucket
- [ ] Set custom TLS v1.2+ domain via Route 53 + ACM (CloudFront default does not enforce)
- [ ] Review verbose mode — logs prompts and retrieved docs (PII risk)
- [ ] File type validation via magic number detection on multimodal uploads
- [ ] Files partitioned by use case ID / user ID / conversation ID (not raw filenames)

---

## Post-Deployment Configuration Checklist

- [ ] S3 lifecycle policies (not set by default; 48h for multimodal files)
- [ ] S3 versioning + cross-region replication for production
- [ ] DynamoDB backups (not enabled by default)
- [ ] CloudWatch alarms on custom dashboard metrics
- [ ] CloudWatch Logs retention (Lambda: never expires by default; API GW: 10-year default) — align to retention policy
- [ ] Cognito groups: `Admin` for dashboard; `${UseCaseName}-Users` per use case
- [ ] Activate cost allocation tags (`AppManagerCFNStackKey`) from management account
- [ ] Activate CloudWatch Application Insights via Systems Manager Application Manager

---

## VPC Configuration Requirements

### Required VPC Endpoints — Use Case Stack
| Type | Endpoint |
|---|---|
| Gateway | DynamoDB, S3 |
| Interface | CloudWatch, SSM Parameter Store, Bedrock (bedrock-runtime, agent-runtime) |
| Interface (optional) | Kendra, SageMaker |

### Anti-Pattern: Shared Solution-Managed VPCs
- Do NOT use "Create VPC for me" VPC across multiple stacks — deleting the owning stack deletes the VPC, breaking dependents

---

## Key AWS Service Recommendations

| Service | Role | When to Use |
|---|---|---|
| Amazon Kendra | RAG knowledge base | NLP-powered search; ~8,000 queries/day per capacity unit |
| Bedrock Knowledge Bases | RAG knowledge base | Simpler setup; OpenSearch Serverless backend |
| AgentCore Runtime | Agent execution | Agent Builder / Workflow Builder production deployments |
| SQS | Request buffering | Async decoupling of API Gateway to Lambda for long inference |
| Inference Profiles | Cross-region routing | Peak traffic bursts; must call from a Region included in the profile |
| CloudFront soft quota | Response Header Policies | Max 20 per account — request increase if >20 deployments |

---

## Cost Reference Points

| Scenario | Approx. Monthly Cost |
|---|---|
| Deployment dashboard, 100 users, us-east-1 | ~$20.12 |
| Text use case, no RAG, 1 user, 100 queries/day | ~$12.39 |
| RAG (Kendra), 8,000 interactions/day | ~$204.26 + KB cost |
| Workflow Builder, 3 agents (infra + runtime + models + memory) | ~$89.16 |

---

## AgentCore Quotas (Hard Limits)

| Quota | us-east-1 | Other Regions |
|---|---|---|
| Active Session workloads/account | 1,000 | 500 |
| Total agents/account | 1,000 | 1,000 |
| Versions/account | 1,000 | 1,000 |

---

## Anti-Patterns to Avoid

- Enabling **verbose mode in production** — logs full prompts and KB documents
- Sharing a **solution-managed VPC** across stacks (deletion cascades)
- Selecting **Provisioned Throughput** for experimental/low-volume workloads (unnecessary cost)
- Deploying **Workflow Builder** without all specialized Agent Builder agents fully deployed first
- Changing **MCP Server creation method** post-deploy (requires full redeploy)
- Exceeding **20 CloudFront Response Header Policies** without pre-requesting quota increase


---

<!-- Source: generative-ai-lens.pdf -->

## Generative AI Lens – AWS Well-Architected: Actionable Reference

---

## Design Principles (6 Core)

- **Controlled autonomy** – guardrails, operational boundaries, cost/safety limits for agentic systems
- **Comprehensive observability** – metrics at every layer: user feedback, model behavior, resource use, security events
- **Resource efficiency** – right-size models empirically; dynamic scaling; avoid over-provisioning
- **Distributed resilience** – redundancy + automated recovery across regions
- **Standardized resource management** – centralized catalogs for prompts, models, permissions
- **Secure interaction boundaries** – least-privilege, input/output sanitization, comms encryption

---

## Responsible AI Dimensions (8 – weight these higher than traditional ML)

- Fairness, Explainability, Privacy & Security, Safety, Controllability, Veracity & Robustness, Governance, Transparency
- Non-obvious: **Veracity** weighted MORE heavily for GenAI vs. traditional ML due to hallucination risk
- Embed governance frameworks pre-launch; easier to scale when controls already exist

---

## GenAI Lifecycle Stages

1. Scoping → 2. Model Selection → 3. Model Customization → 4. Development & Integration → 5. Deployment → 6. Continuous Improvement
- Each stage evaluated against all 6 Well-Architected pillars

---

## Model Selection & Customization Decision Framework

- **Use managed inference (Bedrock)** – when avoiding infrastructure overhead; use cross-region inference or Provisioned Throughput for high-volume
- **Use SageMaker AI** – when you need control over infrastructure, self-hosted models, or custom training
- **Customize only when needed** (GENOPS05): fine-tuning, continued pre-training, distillation – evaluate customized models on same criteria as base models
- **Model distillation** – use to shrink large models for cost/sustainability without full retraining

---

## Agentic AI Pattern Catalog

| Pattern | When to Use |
|---|---|
| LLM-Augmented Workflows | Human-in-loop; structured task augmentation |
| Autonomous Agents | Goal-directed, multi-step without human intervention |
| Hybrid | Mix of autonomous + human oversight triggers |

- Use **supervisor with routing mode** (Bedrock multi-agent) to reduce inter-agent data transfer latency
- Set **timeout mechanisms** on all agentic workflows (GENREL03-BP02)
- Implement **stopping conditions** to control runaway long-running workflows (GENCOST05-BP01)

---

## Security Checklist (GENSEC Best Practices)

- [ ] Least-privilege IAM for all Bedrock/SageMaker endpoints (GENSEC01-BP01)
- [ ] Private VPC networking between FMs and applications (GENSEC01-BP02)
- [ ] Least-privilege for FM data store access (GENSEC01-BP03)
- [ ] Access monitoring via CloudTrail on all GenAI services (GENSEC01-BP04, GENSEC03-BP01)
- [ ] Guardrails for harmful/incorrect output filtering (GENSEC02-BP01)
- [ ] Secure versioned prompt catalog (GENSEC04-BP01)
- [ ] Sanitize and validate all user inputs before FM invocation (GENSEC04-BP02)
- [ ] Permissions boundaries on agentic workflows to prevent excessive agency (GENSEC05-BP01)
- [ ] Data purification filters on training pipelines to prevent poisoning (GENSEC06-BP01)

---

## Operational Excellence Checklist (GENOPS)

- [ ] Periodic functional evaluation with stratified sampling + ground truth (GENOPS01-BP01)
- [ ] User feedback loop (thumbs up/down minimum); store in DynamoDB (GENOPS01-BP02)
- [ ] Monitor all layers: app, service, FM, vector store, knowledge graph (GENOPS02-BP01)
- [ ] CloudWatch alarms on: latency, error rates, throttling, token counts (GENOPS02-BP02)
- [ ] Rate limiting via API Gateway; exponential backoff with jitter (GENOPS02-BP03)
- [ ] Versioned prompt templates in Bedrock Prompt Management (GENOPS03-BP01)
- [ ] Enable `enableTrace=TRUE` on all InvokeAgent calls (GENOPS03-BP02)
- [ ] IaC for all infrastructure (CDK/CloudFormation/Terraform) (GENOPS04-BP01)
- [ ] CI/CD pipeline with approval gates for production (GENOPS04-BP01)
- [ ] GenAIOps: SageMaker Pipelines for training/tuning lifecycle; MLflow for experiment tracking (GENOPS04-BP02)

---

## Reliability Best Practices

- **Throughput**: Use SageMaker Inference Components for self-hosted model scaling; Bedrock Provisioned Throughput or cross-region inference for managed
- **Prompt/model catalog versioning** (GENREL04) – enables rollback
- **Load-balance across regions** (GENREL05-BP01); replicate embeddings cross-region (GENREL05-BP02)
- **Circuit breaker pattern** for repeated FM call failures
- **Fault-tolerance for distributed compute** (GENREL06-BP01) – HyperPod auto-resume

---

## Performance Efficiency Key Practices

- Define ground truth dataset of prompts+responses before go-live (GENPERF01-BP01)
- Load test model endpoints before production (GENPERF02-BP01)
- Tune inference parameters (temperature, top-p) empirically (GENPERF02-BP02)
- Test vector embeddings for latency AND relevance; optimize vector dimensionality (GENPERF04)
- Use managed solutions (Bedrock Knowledge Bases, OpenSearch Serverless) over self-managed where possible (GENPERF03-BP01)

---

## Cost Optimization Framework (GENCOST)

- **Right-size model** – smallest model meeting quality bar (GENCOST01-BP01)
- **Inference paradigm**: on-demand vs. Provisioned Throughput – break-even analysis required (GENCOST02-BP01)
- **Prompt token reduction**: trim system prompts, summarize context, use prompt caching (GENCOST03-BP01/03)
- **Control output length**: set max_tokens; annotate inputs for content filtering (GENCOST03-BP02/04)
- **Vector cost**: reduce embedding dimensions; quantization (GENCOST04-BP01)
- **Agent cost**: stopping conditions prevent runaway token spend (GENCOST05-BP01)

---

## Sustainability Practices

- Auto-scaling + serverless (Lambda, OpenSearch Serverless) to avoid idle GPU/CPU (GENSUS01-BP01)
- Prefer smaller, distilled models when quality permits (GENSUS03-BP01)
- Use efficient customization (fine-tuning over pre-training) (GENSUS01-BP02)
- Optimize chunking/embedding pipelines to minimize reprocessing (GENSUS02-BP01)

---

## Anti-Patterns to Avoid

- Skipping ground truth datasets before deployment
- Manual prompt management without versioning or A/B testing
- Agentic workflows without timeout or stopping conditions
- Self-hosted models without Inference Components (leads to over-provisioned, static infrastructure)
- Monitoring only the FM layer – must monitor all layers (app → service → FM → vector store)
- Applying customization before exhausting prompt engineering and RAG options
- Fixed throttle limits without exponential backoff — causes cascading failures

---

## AWS Service Selection Matrix

| Need | Service |
|---|---|
| Managed FM inference | Amazon Bedrock |
| Self-hosted/custom models | Amazon SageMaker AI |
| RAG / knowledge base | Bedrock Knowledge Bases + OpenSearch Serverless |
| Agent orchestration | Bedrock Agents / Amazon AgentCore |
| Prompt versioning/A/B | Bedrock Prompt Management + Bedrock Flows |
| ML pipeline automation | SageMaker Pipelines |
| Experiment tracking | SageMaker MLflow |
| Monitoring | CloudWatch + CloudTrail + X-Ray |
| Rate limiting | API Gateway |
| Workflow orchestration | Step Functions |
| IaC | CDK / CloudFormation / Terraform |
|


---

<!-- Source: govern-architect-agentic-ai.pdf -->

## Use Case Typology & Governance Maturity Matrix

**Use Case Types (ascending governance rigor)**
- **Simple Chatbot** – Q&A, summarization, internal KB search; lowest risk
- **Personal AI Assistant** – Agentic workflows, user-scoped access, CRM/calendar integration
- **Autonomous Team Agent** – Background workflow execution, ERP integration, human-in-loop at critical points
- **Domain-Specialized Business App** – Industry-specific compliance, rigorous testing required
- **Customer-Facing App** – Highest reliability, security, UX, brand standards; handles PII/payments

**Maturity Stage → Focus**
- Early (chatbots/assistants): foundational governance + 1–2 pilots only; don't build full reference arch
- Growing (team agents/business apps): governance models + architectural patterns
- Advanced (customer-facing): enterprise architecture + advanced agent permissions + full audit

---

## Governance Scope Checklist

- [ ] Centralized registry: all agents documented with capabilities, permissions, security classification, rate limits, data access, ownership, version history, incident history
- [ ] LLM model catalog: approved models per use case, regional availability, quota allocations, deprecated model lifecycle, product owner mapping
- [ ] Quality gate: automated functional/safety tests + human business-appropriateness review before deployment
- [ ] Platform standards: approved frameworks, MCP/A2A protocol versions, sandbox environments with clear boundaries
- [ ] Shadow AI mitigation: make governed path easier than shadow path; responsive approvals + self-service capabilities
- [ ] Tool invocation controls: agent identity-scoped permissions; tools restricted to explicit authorization
- [ ] Agent-to-agent permissions: explicit authorization required for inter-agent invocation
- [ ] Audit/lineage: log full chain of agent+tool invocations; balance detail vs. performance/privacy
- [ ] Regular access reviews + violation escalation procedures

---

## Governance Model Selection Matrix

| Factor | Centralized | Federated | Hybrid |
|---|---|---|---|
| Best for | Regulated industries, early AI maturity | Large enterprises, diverse BUs, mature IT governance | Most enterprises |
| Innovation velocity | Slow | Fast | Balanced |
| Policy consistency | High | Risk of drift | Medium |
| Bottleneck risk | High | Low | Low |
| Cloud strategy fit | Single-cloud + LLM gateway | Multi-cloud | Either |

**Anti-pattern:** Multi-cloud + centralized governance = increased complexity, higher cost, reduced ability to exploit provider innovation

---

## Architecture Layers

**Three-Layer Model**
1. **Applications Layer** – GenAI end-user apps (Amazon Q, Kiro, custom) + non-GenAI business systems (ERP, CRM)
2. **Agents Layer** – Runtime execution, agent registry/catalog, multi-agent coordination, access control
3. **Core Services** – Model access, Tools, Knowledge Bases

**Cross-layer concerns (apply to all layers):** Observability, Security, Discoverability

---

## Model Access Pattern Decision Framework

| Factor | Cloud Native | LLM Gateway |
|---|---|---|
| Compliance/regulated | Acceptable | Preferred |
| Multi-provider needed | No | Yes |
| Latency critical | Preferred | Acceptable (overhead usually negligible vs. inference) |
| Limited ops team | Preferred | Requires API management capability |
| Innovation velocity | Faster | Slower |
| Agentic managed services | Full benefit | Abstraction reduces value |

**Hybrid approach:** Gateway for production; cloud-native for innovation workloads

**AWS Services:**
- Cloud Native: **Amazon Bedrock** (built-in guardrails, unified API)
- Self-hosted models: **Amazon SageMaker**
- Gateway: **AWS Guidance for Multi-Provider Generative AI Gateway** (rate limiting, routing, cost tracking)
- Guardrails (both patterns): **Amazon Bedrock Guardrails** (content filtering, PII redaction, prompt injection prevention)

---

## Tools Pattern Selection Matrix

| Factor | In-Runtime | Direct Remote (MCP) | Tools Gateway |
|---|---|---|---|
| Latency | Lowest | Low | Higher |
| Governance/audit | None built-in | Per-service | Centralized |
| Tool catalog scale | Small/fixed | Small/stable | Large/dynamic |
| Discovery | Hardcoded | Manual | Dynamic catalog search |
| Maturity stage | Exploration | Prototyping | Production at scale |
| Hallucination risk | Increases with tool count | Moderate | Lowest (search prevents context overload) |

**Key non-obvious constraint:** LLMs dynamically select tools at runtime from descriptions — large tool sets degrade context window and increase hallucination; gateway's search/discovery solves this

**AWS Implementation:** **Amazon Bedrock AgentCore Gateway** — native MCP, REST-to-MCP conversion, centralized discovery, auth/audit; **AgentCore Code Execution + Browser** for sandboxed compute/web

---

## Knowledge Base / Vector Store Selection

| Store | Use When |
|---|---|
| **Amazon OpenSearch Service** | Full-text + vector hybrid search; analytics/observability integration; billions of vectors |
| **Amazon Aurora PostgreSQL + pgvector** | Vector search coexists with transactional data; existing PostgreSQL investment |
| **Amazon S3 Vectors** | Massive scale, cost-sensitive (up to 90% cost reduction); sub-second query acceptable |
| **Bedrock Knowledge Bases + GraphRAG** | Semantic + relationship-based retrieval from unstructured data |
| **Amazon Neptune Analytics** | Fast in-memory graph analytics; tens of billions of relationships |
| **Amazon Neptune** | Low-latency transactional graph workloads; property/RDF graphs |

**Fully managed RAG:** **Amazon Bedrock Knowledge Bases** handles ingestion, chunking, embedding, vector storage, retrieval pipeline

---

## Security Infrastructure Checklist

- [ ] **IAM + IAM Identity Center** – fine-grained access, federated auth
- [ ] **Amazon Bedrock Guardrails** – content filtering, topic constraints, PII protection
- [ ] **Amazon Bedrock AgentCore Identity** – identity propagation across agent/tool invocations
- [ ] **AWS KMS** – encryption at rest and in transit
- [ ] **Amazon Macie** – sensitive data discovery in knowledge bases
- [ ] **AWS WAF** – protect exposed agent interfaces
- [ ] **VPC + AWS PrivateLink** – network isolation between components
- [ ] **AWS Security Hub** – centralized posture management
- [ ] **AWS CloudTrail** – API activity logging for compliance/audit

---

## Observability Infrastructure

- **Amazon Bedrock AgentCore** – out-of-box monitoring/tracing; OpenTelemetry export
- **Amazon CloudWatch** – metrics, logs, alarms, custom dashboards
- **Amazon OpenSearch Service** – advanced log analytics, pattern detection
- **Amazon EventBridge** – event-driven alerting and automation
- **AWS Cost Explorer + AWS Budgets** – cost allocation per model inference, compute, storage, transfer

**Required observability dimensions:** end-to-end request tracing, response time/success rates, cost attribution by BU/app, hallucination rate monitoring, adoption analytics

---

## Anti-Patterns to Avoid

- Building full reference architecture on first iteration — pilot 1–2 use cases first
- Centralized governance in multi-cloud = abstraction overhead kills innovation benefit
- In-runtime tools with large tool catalogs — context window overload, hallucination increases
- Logging all intermediate agent steps indiscriminately — balance audit completeness vs. privacy/performance
- Treating LLM abstraction (gateway) as equivalent to traditional cloud abstraction — agentic managed services break this assumption
- Highly centralized governance in autonomy-oriented cultures — will be circumvented (shadow AI)
- Exhaustive documentation — focus on decision rationale, patterns, integration points only

---

## Citizen Developer Governance Controls

- Role-based certification → permissions expand as competence demonstrated
- Start with limited capabilities; extend on demonstrated competence
- Pre-built compliant agent templates, tool integrations, prompt patterns as starting points
- Embedded platform guidance enforcing policies automatically
- Training on principles + risk reasoning (not rigid rules)


---

<!-- Source: navigating-security-landscape-genai.pdf -->

## Generative AI Security Scoping Matrix

- **Scope 1–2** (off-the-shelf/SaaS AI): Buyer's perspective — focus on data governance, review enterprise agreements, clarify what data is shareable
- **Scope 3–5** (custom/internally built AI): Builder's perspective — conduct threat modeling, assume more control AND more responsibility
- Complexity and security rigor increase progressively from Scope 3 → 5
- Scope 1 apps typically lack enterprise data security/compliance controls; Scope 2 typically include them

## Threat Vectors & Mitigations

**Context Window Overflow**
- Limit/sanitize input size before reaching model
- Real-time monitoring with alerts at capacity threshold; truncate non-essential data

**Agent Vulnerabilities**
- Least privilege for all agents and external integrations
- Continuous audits, code reviews, security patching
- Sandbox/isolate agents from sensitive system components

**Indirect Prompt Injection**
- Context-aware input filters (WAF alone is insufficient — use specialized trained models)
- Multi-stage layered input checks
- Train users/admins to recognize injection signs

**Adversarial Exploits**
- Contextual filters (beyond keyword detection)
- ML-powered adaptive filters that learn new techniques
- Defense-in-depth: refusal classifiers + real-time input monitoring

**Trust & Security Boundaries**
- Classify data by sensitivity before any AI integration
- Map all data flows input → output
- Secure APIs with auth + continuous input validation
- Enforce least privilege for users, agents, integrations

**Reliability Risks**
- Modular architecture to isolate faults
- Multiple validation layers before outputs reach users
- Human-in-the-loop for critical decisions and low-confidence outputs

**Sensitive Data Isolation**
- Data minimization — expose only what the task requires
- Differential privacy to prevent reconstruction from outputs
- Prefer RAG with strong AuthZ/AuthN over fine-tuning
- Never include sensitive data in prompts

**Overprivileged Agents / Logging / Caching**
- RBAC to restrict agent access
- Anonymize logs — never capture sensitive data in plaintext
- Encrypt cached data; enforce strict expiration policies

## Anti-Patterns to Avoid

- Outright banning AI → drives shadow AI use (Scope 1 consumer tools on corporate data)
- Relying on perimeter security or WAF alone for prompt injection defense
- Using fine-tuning over RAG when data sensitivity is a concern
- Centralizing all security reviews in one team (creates velocity bottleneck)
- Logging prompt inputs/outputs without anonymization
- Allowing data science teams to pull production data to local workstations

## Architectural Best Practices

- **Modular architecture**: decouple components for fault isolation
- **Layered defenses**: validate inputs at multiple stages, not just entry point
- **RAG over fine-tuning**: better access control surface (AuthZ/AuthN per query)
- **Keep data in cloud**: local workstation copies are nearly uncontrollable even with DLP tools
- **Audit-based access** (vs. block-based): model after healthcare PHI access — allow + monitor anomalies

## AWS Service Recommendations

- **Amazon Bedrock Guardrails**: minimize harmful/biased content generation; apply for all public-facing LLM apps
- **Security Lakes + AI monitoring dashboards**: track model usage, costs, prompt I/O, policy violations
- **Endpoint monitoring**: detect unauthorized shadow AI usage

## Governance & Compliance Checklist

- [ ] Categorize all use cases using the 5-scope scoping matrix
- [ ] Conduct threat modeling aligned to MITRE ATLAS + OWASP Top 10 for LLMs
- [ ] Define AI agency level (autonomy scope) for each agent before deployment
- [ ] Set explicit risk thresholds: data exposure AND AI safety (bias, hallucinations, harmful content)
- [ ] Align risk framework to NIST AI RMF
- [ ] Track ISO 42001 for potential EU AI Act equivalency recognition
- [ ] Establish incident response plans matched to logging capabilities
- [ ] Deploy observability: monitor active models, costs, guardrail enforcement

## Organizational Model

- **Scaled security** (embed security in data science teams) outperforms centralized security gatekeeping
- "Shift left" security: fast feedback, enablement mindset ("yes, but" vs. "no")
- AWS Security Guardians pattern: train non-security staff to do reviews and escalate appropriately
- Shadow AI mitigation requires dual action: provide approved tooling AND deploy monitoring

## Regulatory Landscape (Actionable Only)

- EU AI Act: risk-based; high-risk (healthcare, law enforcement) may require human-in-the-loop or prohibition
- US: patchwork of state/federal regulation likely; use NIST AI RMF proactively
- ISO 42001 + HITRUST AI controls: implement now ahead of enforcement
- GDPR re-identification standard (EU): if person can be re-identified, data is NOT considered de-identified


---

<!-- Source: security-reference-architecture.pdf -->

## AWS Security Reference Architecture – Actionable Reference Sheet

## Account Structure & Organizational Design

- **Mandatory OUs**: Management, Security (Tooling + Log Archive), Infrastructure (Network + Shared Services), Workloads (Application)
- **Separation of duties rule**: Network account and Shared Services account are siblings — teams managing shared services should NOT have access to Network accounts
- **One application per account**: Prevents comingling of roles, permissions, data, and encryption keys
- **Workloads OU child patterns** (choose one):
  - Child OUs by environment (prod/staging/test/dev) → child accounts per app
  - Child OUs per application → child accounts per environment
- Use SCPs at OU level for environment-specific or app-specific controls

## Delegated Administrator Pattern

- **Always prefer delegated admin** over managing from Management account
- Register member account as delegated admin for: GuardDuty, Security Hub, Config, Macie, Inspector, Firewall Manager, IAM Access Analyzer, IAM Identity Center
- IAM Identity Center delegated admin must reside in same account as the AD directory (→ Shared Services)
- Only one delegated admin per service at a time; registration requires Management account credentials
- Tightly restrict access to delegated admin accounts

## Security Services Deployment Matrix

| Service | Account | Scope |
|---|---|---|
| CloudTrail (org trail) | Security Tooling | Org-wide |
| Security Hub | Security Tooling (delegated) | Org-wide aggregation |
| GuardDuty | Security Tooling (delegated) | All accounts |
| AWS Config | Security Tooling (delegated) | All accounts |
| Security Lake | Security Tooling (delegated) | Org-wide |
| Macie | Security Tooling (delegated) | All accounts |
| IAM Access Analyzer | Security Tooling (delegated) | All accounts |
| Firewall Manager | Security Tooling (admin) | Org-wide |
| Inspector | Security Tooling (delegated) + Application | Per-account scanning |
| AWS KMS | Security Tooling + Application | Keys co-located with resources |
| Secrets Manager | Application account | Closest to usage |
| Private CA (root) | Security Tooling | Shared via RAM |
| Systems Manager | Management + Shared Services + Application | Layered |

## Phased Implementation Approach

1. **Build OU and account structure** — Organizations, Control Tower, SCPs
2. **Strong identity foundation** — IAM Identity Center, MFA, least privilege, eliminate static credentials
3. **Maintain traceability** — CloudTrail org trail, Config, Security Hub, EventBridge
4. **Security at all layers** — GuardDuty, Inspector, Macie, WAF, Network Firewall
5. **Protect data in transit/at rest** — KMS, ACM, Private CA, Secrets Manager, TLS enforcement
6. **Prepare for security events** — Forensics account, IR runbooks, Step Functions automation

## Perimeter Security Patterns

**Pattern A — Centralized (Network account)**
- Use when: regulated industries, specialized networking team, simplified log aggregation
- Tradeoffs: bottleneck for changes, application teams wait on networking team, shared quotas
- Firewall Manager with auto-remediation enforces WAF web ACLs across org

**Pattern B — Distributed (Application accounts)**
- Use when: team autonomy required, per-workload customization, independent service quotas
- Tradeoffs: inconsistent configurations, more developer overhead
- Firewall Manager still enforces baseline rules (AWS managed core rule set + IP reputation list)
- Application teams can add app-specific WAF rules on top of Firewall Manager baseline

**DNS Firewall vs. Network Firewall** (non-obvious):
- DNS Firewall: filters outbound DNS queries through Route 53 Resolver — use for DNS exfiltration prevention
- Network Firewall: filters network + application layer traffic but has no visibility into Route 53 Resolver queries
- Use both together for domain-based filtering across two different network paths

## Layered Defense Checklist (Application Account)

- [ ] EC2: IMDSv2 enabled, EBS encryption enabled by default, Nitro system
- [ ] OS/Software: Inspector vulnerability scanning, Systems Manager Patch Manager
- [ ] Network: Private subnets, VPC security groups per tier, VPC endpoints (KMS, SSM, S3), Traffic Mirroring for sensitive workloads
- [ ] Account: GuardDuty, Security Hub, CloudTrail, Config, IAM Access Analyzer, Macie
- [ ] Cross-account: AWS RAM controls resource sharing; SCPs enforce org-wide permissions

## Key Security Design Principles (Well-Architected Alignment)

- **Strong identity foundation**: Least privilege, centralized IdP, no long-term static credentials
- **Enable traceability**: Real-time alerts, automated investigation via EventBridge + Step Functions
- **Security at all layers**: Preventive AND detective controls at edge, VPC, OS, app, code
- **Automate security**: IaC (CloudFormation/Terraform) for all controls; version-controlled templates
- **Keep people away from data**: Session Manager instead of SSH; no bastion hosts
- **Protect data**: Classify by sensitivity; encrypt in transit (TLS 1.2+) and at rest (KMS)
- **Prepare for events**: Forensics account pre-provisioned; IR simulations run regularly

## Anti-Patterns to Avoid

- Managing security services from Management account instead of delegated admin accounts
- Storing KMS keys only in Security Tooling — keys should co-locate with resources
- Public S3 bucket access — block at account level by default
- SSH/open inbound ports — use Session Manager instead
- Hardcoded credentials — use Secrets Manager API calls
- Centralized perimeter only — creates single team bottleneck and shared quota contention
- Single AWS account for all workloads — prevents separation of duties and blast radius containment
- Importing ACM certificates without monitoring expiration (auto-renewal only works for DNS-validated)

## Identity Management Decision Framework

- **Workforce SSO**: IAM Identity Center + corporate IdP (Okta, Azure AD, Ping, AD FS) via SAML 2.0
- **Machine-to-machine**: IAM roles with instance profiles; no long-term access keys
- **Customer identity**: Amazon Cognito (user pools + identity pools); integrate with Verified Permissions for fine-grained authz
- **Fine-grained authorization**: Amazon Verified Permissions (Cedar policies) — externalizes authz from app code; supports PBAC = RBAC + ABAC
- **Multi-Region AD**: AWS Managed Microsoft AD with multi-Region replication in Shared Services account
- **Fallback**: If IAM Identity Center limitations apply (single Region, single IdP, single delegated admin) → use IAM federation with SAML 2.0

## Log Archive Strategy

- Central S3 bucket in Log Archive account for all org logs
- CloudFront + WAF logs: replicate to Log Archive even if stored locally
- Security Lake in Security Tooling for normalized, queryable security data
- CloudTrail org trail → Log Archive; local account trails optional for application teams
- Never allow Log Archive account principals to delete or modify logs

## IaC Deployment Guidance

- All SRA patterns deployable via CloudFormation or Terraform
- Control Tower environments: use Customizations for Control Tower (CfCT)
- Non-Control Tower: use AWS Organizations-based deployment
- Account Factory auto-provisions new accounts with approved configuration templates
- Treat IaC like application code: test before deploy, version control all guardrails


---

<!-- Source: strategy-accelerate-software-dev-lifecycle-gen-ai.pdf -->

## 5-I Framework for AI-Powered SDLC

- **Investigate** – Highest use in Requirements/Planning; apply to requirements analysis, legacy code examination, backlog optimization, root cause analysis
- **Integrate** – Highest use in Implementation, Deployment, Ops/Maintenance; automate code gen, test cases, pipelines, deployments
- **Interact** – High across all phases; AI assistants for contextual Q&A, troubleshooting, SOPs
- **Iterate** – Highest use in Requirements/Planning and Ops; dynamic backlog reordering, adaptive deployment plans, sprint retrospective automation
- **Impact** – Highest use in Requirements/Planning, Implementation, Deployment, Ops; metrics, benchmarking, bottleneck prediction

### SDLC Phase × Dimension Priority Matrix
| Phase | Highest-Priority Dimensions |
|---|---|
| Requirements & Planning | Investigate, Interact, Impact |
| Design & Architecture | Interact |
| Implementation | Integrate, Impact |
| Testing | Integrate |
| Deployment | Integrate, Impact |
| Ops & Maintenance | Integrate, Interact, Impact |

---

## Foundational Capabilities (10 Required)

- Project Management, Requirement Management, Architecture & Design, Collaboration, DevSecOps, Operation & Maintenance, AI Assistants, Analytics & Insights, Knowledge Management, Extensibility
- **Cross-cutting capabilities** (apply to all SDLC phases): Documentation mgmt, Knowledge sharing, Project asset mgmt, AI Assistant, Analytics & Insights, Knowledge Management

---

## Key AWS Service Recommendations

- **Amazon Q Developer** – IDE-integrated code gen, inline suggestions, code reviews, code modernization, dependency upgrades
- **Amazon Q Business** – Natural language Q&A over internal docs, SOPs, cross-tool task automation
- **Amazon Bedrock** – Custom workflow automation, fine-tuning on org-specific codebases, architecture/design generation, extensible FM access
- **Amazon SageMaker AI** – ML model training, performance analytics, predictive insights

---

## Best Practices Checklist

- [ ] Implement end-to-end integrated toolchain — eliminate manual handoffs and context switching
- [ ] Embed AI in every CI/CD stage: commit analysis, security scanning, auto-policy updates
- [ ] Automate: boilerplate code, test case generation, documentation updates, project plan drafts
- [ ] Fine-tune AI models on org-specific codebases, architecture patterns, domain knowledge
- [ ] Build platform-based approach: single integrated platform vs. disparate AI tools
- [ ] Implement AI-powered knowledge base with natural language search
- [ ] Conduct quarterly reviews of CI/CD pipeline metrics (build times, deploy frequency, error rates)
- [ ] Use AI for sprint retrospective → actionable improvement automation
- [ ] Integrate extensibility via APIs/SDKs into Jira, Jenkins, IDEs, VCS, code review tools

---

## DevSecOps Pipeline Specifics

- AI analyzes code commits in near real time → predicts integration issues before they occur
- Auto-update security policies from threat intelligence feeds
- Log aggregation + AI → near real-time anomaly detection and root cause correlation
- AIOps: correlate events across distributed systems, predict failures, automate routine maintenance
- Capability mapping: CI/CD → Testing+Deployment phases; DevOps Security → Implementation+Testing+Ops

---

## ROI / Success Metric Framework

### Deployment Velocity
- Time to market (idea → production)
- Sprint velocity (story points/sprint)
- Code commit frequency
- Pull request resolution time
- Release velocity (releases/quarter)

### Code Quality
- Defect density reduction
- Code coverage % increase
- Technical debt decrease over time
- Static code analysis scores

### Operational Efficiency
- Deployment frequency increase
- MTTR reduction
- Change failure rate decrease

### Team Productivity & Satisfaction
- Productivity % improvement per task
- Team satisfaction survey score
- Knowledge search time reduction
- Onboarding time reduction

### Business Impact
- Feature adoption rate
- Customer satisfaction score (CSAT)
- Revenue impact (direct: release velocity; indirect: productivity gains)

### Measurement Process
1. Establish baselines before any AI implementation
2. Set incremental, realistic targets
3. Implement automated continuous monitoring
4. Quarterly/biannual formal review sessions
5. Iterate implementation based on findings

---

## Anti-Patterns to Avoid

- Fragmented toolchain requiring manual handoffs between SDLC phases
- Using AI only for code generation — must span all SDLC phases
- Managing multiple disparate AI tools vs. unified platform
- One-time AI implementation without continuous refinement process
- Manual documentation maintenance — should be AI-auto-generated from code changes
- Ignoring extensibility — AI tools must integrate with existing Jira, Jenkins, IDEs

---

## Persona → Use Case Ownership (Non-Obvious)

- **Product Owner**: Backlog reordering, technical debt logging
- **Scrum Master**: Effort estimation, workload distribution, sprint planning facilitation
- **Solutions Architect**: Reverse engineering legacy code, identifying refactor candidates
- **Site Reliability Engineer**: Change failure rate tracking, MTTR monitoring, performance trend analysis
- **DevOps Engineer**: Change impact analysis, cross-platform connectors, custom automation workflows
- **Business Analyst**: Feature-to-KPI impact analysis


---

<!-- Source: strategy-data-considerations-gen-ai.pdf -->

## Data Lifecycle Stages for Gen AI

- **Preparation**: Deduplicate, remove PII, filter toxic content, normalize format; even small % bad data causes outsized output errors
- **RAG Pipeline Steps**: Ingest/filter → parse/extract → chunk → embed → index/search
- **Chunking Strategies**: Token-based (uniform size), Hierarchical (preserves context structure), Semantic (coherence-based, best relevancy)
- **Embedding selection**: Match embedding model to domain; improves semantic search accuracy
- **Indexing**: Use ANN (Approximate Nearest Neighbor) for high-dimensional vector search speed
- **Fine-tuning types**: Domain (unsupervised, improves terminology/tone) vs. Task (supervised, input-output pairs for specific function)
- **Model distillation**: Train small "student" model on teacher outputs; reduces data privacy risk, lowers compute cost
- **Evaluation datasets**: Use golden datasets (manual Q&A pairs), synthetic data, or real customer interactions with PII controls
- **Feedback loops**: Capture prompts + responses + ratings → feed into prompt tuning, RAG updates, or periodic fine-tuning

## When to Use Each Approach

| Approach | Use When |
|---|---|
| Prompt engineering only | Most use cases; lowest complexity |
| RAG | Knowledge freshness required; grounding needed to reduce hallucinations |
| Fine-tuning | Domain jargon, tone, or task-specific format critical; large-scale enterprise |
| Distillation | Compute efficiency priority; privacy-sensitive training data |
| RLHF | Alignment to human preferences required post-deployment |

## Security Threat Checklist

- **PII in prompts**: Mask/anonymize before sending to any model API
- **Data at rest**: Encrypt training sets, fine-tuning data, vector DBs; apply fine-grained access controls
- **Data in transit**: Enforce TLS/SSL on all prompt/response/retrieval exchanges
- **Least privilege**: Models/apps retrieve only data the requesting user is authorized to access; enforce RBAC
- **Audit logging**: Track data access, transformations, model interactions; detect anomalous queries
- **RAG knowledge base**: Limit write access; moderate contributions; monitor for injected misleading docs
- **PII output leakage**: Apply runtime prompt filters; monitor for memorized training data in outputs
- **Data masking**: Tokenize PII, financial records, proprietary data before model processing

## Anti-Patterns to Avoid

- Sending raw customer/PII data in third-party LLM API prompts
- Allowing unrestricted user contributions to RAG knowledge base (poisoning risk)
- Using LLMs for tabular/CSV data interpretation without validation (poor structural understanding)
- Fine-tuning without data governance controls on who edits training sets
- Deploying without feedback loops or drift monitoring
- Assuming fine-tuning is required — most use cases are met with prompt engineering + RAG

## Security Threat Mitigations

- **Hallucinations**: Use RAG for grounding; self-consistency prompting; chain-of-thought prompting; human review gates for critical outputs
- **Data poisoning**: Version-control data pipelines; vet/curate sources; anomaly detection on knowledge base modifications; adversarial testing on data copies
- **Prompt injection**: Input validation; output monitoring; sandboxed agent permissions (see OWASP LLM Top 10)
- **Model inversion/memorization**: Output filtering; watermarking; runtime PII detection

## Agentic AI-Specific Data Risks

- Requires identity management and traceability for each agent action
- Agent permissions must follow least-privilege; scope data access per task
- Audit trails essential — agents can chain actions that amplify data exposure

## Maturity Model: 4 Adoption Stages

| Stage | Data Focus | Key Actions |
|---|---|---|
| **1. Envision** | Assess data assets | Inventory unstructured/multimodal sources; identify PII exposure |
| **2. Experiment** | Stand up pipelines | Build RAG experiments; vector DB setup; mask PII; draft governance framework |
| **3. Launch** | Production hardening | Deploy encryption + RBAC + least privilege; data lineage tracking; continuous compliance auditing; use Amazon Q Business for access control |
| **4. Scale** | Automation & democratization | Federated data access; automated DLP + compliance monitoring; AI CoEs; feedback loop + anomaly detection at scale |

## AWS Service Recommendations

- **Amazon Bedrock**: Managed fine-tuning, continuous pre-training, model evaluation, knowledge bases for RAG
- **Amazon Q Business**: Enforce user-level data access controls in GenAI apps
- **Amazon SageMaker**: RLHF implementation, custom model training
- **AWS Glue Data Quality**: Automated data governance, sensitive data detection in pipelines
- **AWS Lake Formation**: Access control for data lakes feeding AI pipelines
- **Bedrock Evaluations**: Benchmark model performance against ground truth datasets

## ROI / Success Metric Framework

- **Envision**: Define use cases tied to business objectives
- **Launch**: Measure operational efficiency gains, cost optimization, response accuracy rates
- **Scale**: Track revenue growth, cost reduction, customer satisfaction; embed AI literacy via CoEs
- **Ongoing**: Monitor data drift, hallucination rates, model performance degradation, compliance audit pass rates

## Synthetic Data Use Cases

- Healthcare: Augment medical image datasets while protecting patient data
- Finance: Simulate market scenarios for risk modeling without sensitive exposure
- Autonomous vehicles: Generate rare/edge-case driving scenarios
- General: Overcome data scarcity for traditional ML use cases blocked by privacy constraints


---

<!-- Source: strategy-enterprise-ready-gen-ai-platform.pdf -->

## Four-Layer Architecture for Enterprise GenAI on AWS

- **Layer 1:** Data & compute infrastructure
- **Layer 2:** Approved foundation models & tools
- **Layer 3:** Security & governance
- **Layer 4:** Repeatable application patterns

---

## Layer 1: AWS Service Recommendations — Infrastructure

| Need | AWS Service |
|---|---|
| Serverless FM access | Amazon Bedrock |
| App hosting | Amazon EC2 (general-purpose) |
| Vector storage (managed) | Amazon Bedrock Knowledge Bases |
| Vector storage (flexible) | Amazon OpenSearch Service or Amazon RDS (pgvector) |
| Embedding cache | Amazon ElastiCache |
| Model training/fine-tuning | Amazon SageMaker AI |
| Large-scale training | EC2 UltraClusters (thousands of GPUs) |
| Purpose-built ML accelerator | AWS Trainium (up to 50% faster, lower cost) |
| Inference chips | AWS Inferentia / AWS Neuron |
| Cost-optimized training | SageMaker Managed Spot Training (up to 90% savings) |
| Event-driven GenAI | AWS Lambda |
| Monitoring | Amazon CloudWatch |
| Data prep for training | AWS Glue |

---

## Layer 2: Model Evaluation Framework

### Evaluation Metrics — With Ground Truth
- **ROUGE-L:** Coherence and content overlap
- **Cosine similarity:** Semantic/contextual understanding
- **METEOR:** Word alignment + semantic matching
- **Binary similarity:** Exact match (command generation)
- **LLM-as-a-judge:** Scaled quality rating by another LLM

### Evaluation Metrics — Without Ground Truth
- **LLM-as-a-judge:** Assess readability, freshness, completeness
- **RAG evaluation:** Compare Knowledge Bases; assess retrieval + response quality

### Evaluation Dimensions (Key Criteria)
- Correctness, Completeness, Readability, Freshness
- Sensitive data suppression, Accuracy, Coherence
- Factuality, Comprehensiveness

### AWS Tools for Model Evaluation
- Amazon SageMaker Clarify — bias detection, quantify model risk
- Amazon Bedrock — built-in model evaluation jobs

---

## Layer 2: Model Selection Decision Rules
- Largest model ≠ best model for every use case
- **Start** proof-of-concept with top-tier models (validate business value)
- **Then** systematically test smaller models against benchmarks for cost optimization
- Track: inference latency, throughput, error rates, cost per inference

---

## Layer 3: Security Controls Checklist

- **IAM roles (minimum 4-tier):**
  - Evaluation role — sandbox only, coordinate with legal/procurement
  - General access role — standard FM usage
  - Fine-tuned model access role — proprietary-data models
  - Specialized model access role — high-cost, edge use cases
- **AWS PrivateLink** — invoke Bedrock/SageMaker from within VPC; no public internet
- **Amazon Bedrock Guardrails** — filter requests and responses
- **Invocation logging** — store to S3 or CloudWatch Logs for compliance
- **Defense-in-depth** — layered controls; no single point of failure
- **OWASP Top 10 for LLMs** — address prompt injection, data poisoning, output bias

### Core Security Disciplines
- Governance & compliance, Legal & privacy, Risk management
- Controls (input sanitization, output filtering, access control)
- Resilience (model redundancy, fallback mechanisms, SLA coverage)

---

## Layer 4: Named Application Patterns (Pattern Catalog)

| Pattern | Primary AWS Services |
|---|---|
| RAG assistants | Bedrock Knowledge Bases, OpenSearch, pgvector |
| AI-powered assistants | Amazon Bedrock, Amazon Q Business |
| Agentic workflows | Amazon Bedrock Agents |
| Intelligent document processing | Amazon Textract, Bedrock |
| Generation & summarization | Amazon Bedrock |
| Code assistants | Amazon Q Developer, Amazon CodeGuru |
| Multimodal AI | Bedrock (multimodal FMs), Rekognition, Transcribe, Polly |

---

## Organizational Governance Structure

- **AI Center of Excellence (AI CoE):** Cross-org guidance, best practices, business unit engagement
- **Model Governance Committee:** FM evaluation criteria, usage approvals, ethical AI compliance, legal/procurement coordination
- **Pattern governance process:** Centralized approval and maintenance of standard patterns
- **Enterprise access framework:** Streamlined onboarding to Amazon Q Business / Q Developer

---

## Pattern Maturity Model
- **Experimental** → **Proven** → **Enterprise-Standard**
- Use classification to guide team pattern selection decisions

---

## Performance Monitoring Framework
- Dashboards: inference latency, throughput, error rates, cost per inference
- Alerts: anomaly detection, performance degradation
- Regular model performance reviews vs. business benchmarks
- Cost allocation tags + budget monitoring per use case / business unit

---

## Anti-Patterns to Avoid
- Shipping prototypes directly to production without governance layers
- Assuming the largest FM is always the best choice
- Treating security/governance as post-implementation concerns
- No ground-truth evaluation before enterprise model deployment
- Duplicating patterns across teams without a centralized pattern library
- Single-role IAM access to all model tiers

---

## Implementation Sequence (Staged Adoption)
1. Assess infrastructure readiness (use AWS Generative AI Workload Assessment)
2. Start with Amazon Bedrock + general-purpose compute
3. Add vector storage (Bedrock Knowledge Bases or OpenSearch) as needs grow
4. Establish AI CoE + Model Governance Committee
5. Build pattern library with reference architectures and code templates
6. Adopt MLOps to automate model lifecycle (dev → test → deploy)
7. Scale successful patterns gradually with controls in place

---

## ROI / Success Metric Framework
- **Business:** Measurable value from prototype → production conversion
- **Development velocity:** Reduced time via reusable patterns and standardized tooling
- **Cost:** Cost per inference; spot training savings (up to 90%); right-sized model selection
- **Security:** Audit log coverage, guardrail hit rate, access policy compliance
- **Quality:** Evaluation scores (ROUGE-L, cosine similarity, LLM-as-a-judge) tracked over time
- **Adoption:** Teams onboarded, patterns reused, cross-team collaboration metrics


---

<!-- Source: strategy-gen-ai-maturity-model.pdf -->

## AWS Generative AI Maturity Model – Reference Sheet

## Four Maturity Levels (Envision → Experiment → Launch → Scale)

- **Level 1: Envision** – No formal projects; basic awareness; use case exploration; cultural readiness assessment
- **Level 2: Experiment** – Structured PoCs; small teams; foundational governance; model/tooling selection
- **Level 3: Launch** – Production deployments; ITIL integration; SLA frameworks; responsible AI policies; monitoring
- **Level 4: Scale** – Reusable components; self-service platform; standardized patterns; automated governance; enterprise-wide RACI

> Note: Levels are not strictly sequential — teams may operate at different levels simultaneously across use cases

---

## Six Pillars of Adoption (aligned to AWS CAF)

- **Business** – Strategic alignment, use case ROI, RACI ownership
- **People** – Skills gaps, champions, CoE, certification programs
- **Governance** – Risk management, responsible AI, ethics frameworks, architecture review board
- **Platform** – Infrastructure, tooling, IaC, CI/CD, reusable components
- **Security** – Data privacy, access control, prompt injection defense, guardrails
- **Operations** – Model lifecycle, monitoring, alerting, ITIL processes, runbooks

---

## Key Activities by Level

### Level 1: Envision
- Map use cases to business objectives; identify high-value data sources
- Assess cultural and change management readiness; identify skill gaps
- Conduct AI awareness workshops, hackathons, executive briefings
- Explore Amazon Bedrock (FM access) and SageMaker AI (experimentation)
- Identify security implications: data privacy, access control, prompt injection risks

### Level 2: Experiment
- Define/refine use cases for PoC; build proofs of concept
- Evaluate and select FM models and tooling
- Measure business benefits realization
- Initialize an operating model; establish foundational governance

### Level 3: Launch
- Sign off on RACI matrix v1
- Implement CI/CD pipelines and IaC for gen AI solutions
- Deploy **Amazon Bedrock Guardrails** for safety/privacy standardization
- Establish SLA frameworks, monitoring dashboards, escalation paths
- Maintain CMDB records; follow ITIL change/asset management
- Track data lineage, provenance, quality metrics (data observability)

### Level 4: Scale
- Build reusable microservices, automated evaluation pipelines
- Create standardized templates: RAG implementations, agentic workflows
- Implement **Model Context Protocol (MCP)** for third-party integrations
- Deploy self-service internal portal with API-first + component marketplace
- Use inner-source / crowd-source development model
- Run AI certification programs via CoE; mentorship programs

---

## AWS Service Recommendations

| Service | When to Use |
|---|---|
| **Amazon Bedrock** | FM access for all levels; guardrails at Level 3+ |
| **Amazon Bedrock Guardrails** | Standardize safety/privacy controls at scale |
| **Amazon SageMaker AI** | Custom model experimentation and fine-tuning |
| **Amazon Q Business** | Enterprise knowledge/chat applications |
| **Amazon Q Developer** | Developer productivity use cases |
| **Amazon CloudWatch** | Metrics, alerting, model performance monitoring |
| **Amazon QuickSight** | Advanced analytics visualization at Level 4 |

---

## Focus Areas by Adoption Stage

- **Innovation & Feasibility** (L1–L2) – Validate use cases; assess dataset availability/quality
- **Integration & Efficiency** (L2–L3) – Embed gen AI into existing business processes
- **Scalability & Optimization** (L3–L4) – Scale apps; continuous performance improvement
- **Transformation & Leadership** (L4+) – Competitive differentiation; strategic shifts

---

## Transformation Strategy Checklist (Level-to-Level)

**L1 → L2:**
- [ ] Form cross-functional gen AI squads (IT + business + security + SMEs)
- [ ] Create use case prioritization matrix (feasibility × business impact × strategic fit)
- [ ] Secure PoC budget and personnel
- [ ] Upskill on: Bedrock, SageMaker AI, prompt engineering, RAG, agentic AI
- [ ] Establish preliminary governance (compliance, risk, ethics)

**L3 → L4:**
- [ ] Formalize RACI matrix across organization
- [ ] Audit existing implementations for reusable patterns/components
- [ ] Assess tech stack readiness to scale; design modular architecture
- [ ] Build self-service internal developer platform (IDP)
- [ ] Establish inner-source practices and component marketplace
- [ ] Automate incident response and capacity planning
- [ ] Review data governance model for self-service scalability

---

## Anti-Patterns to Avoid

- **Pilot fatigue** – 88% of AI pilots fail to reach production; avoid PoCs without defined production path
- **Siloed maturity assessment** – Don't treat the organization as one uniform maturity level
- **Overly centralized data governance** – Blocks scaling across business units
- **Skipping ITIL integration** – Leads to operational gaps at Level 3+
- **No RACI until scale** – Governance debt accumulates; define RACI at Level 3 minimum

---

## ROI / Success Metrics Framework

- **Business value dashboards** – Operational efficiency, cost/resource utilization tracking
- **Model performance monitoring** – Guardrail violations, latency, accuracy
- **Adoption metrics** – Number of gen AI apps in production, departments using AI
- **Developer productivity** – Reduced cognitive load, platform reuse rate
- **Data quality KPIs** – Lineage, provenance, gap identification pre-scale
- **Governance compliance** – Architecture endorsements, responsible AI policy coverage
- **Customer feedback loops** – Regular performance reviews with automated feedback collection


---

<!-- Source: strategy-operationalizing-agentic-ai.pdf -->

## Agent Autonomy Maturity Model (5 Stages)
- **Observer** – Surfaces insights (e.g., brand sentiment monitoring)
- **Assistant** – Supports human decisions (e.g., deal advisory synthesis)
- **Autonomous** – Acts independently within boundaries (e.g., dynamic resource allocation)
- **Orchestrator** – Coordinates multi-agent workflows (e.g., supply chain optimization)
- **Innovator** – Generates strategic possibilities (e.g., new revenue stream identification)

## Agent Scoping Decision Framework
Before building, answer:
- What specific outcome is the agent responsible for?
- Who is it acting on behalf of, and who benefits?
- Where does autonomy begin and end?
- What happens when it fails?
- Give the agent a job title, not a feature label

## Multi-Agent Architecture Patterns
- **Swarm** – Parallel, peer-to-peer coordination
- **Graph** – Dependency-aware task routing
- **Hierarchical** – Supervisor/subordinate delegation
- **Arbiter Agent** – Neutral policy-aware router; enforces compliance boundaries without centralizing control; coexists with peer-to-peer agents

## Agent Role Taxonomy
- **Decision agents** – Policy enforcers, resource allocators, risk evaluators
- **Knowledge agents** – Context aggregators, pattern recognizers, anomaly detectors
- **Execution agents** – Task executors, quality controllers, integration managers

## Design Principles & Architectural Best Practices
- Identity-first: every agent needs verifiable identity, scoped IAM permissions, traceable execution
- Zero-trust runtime: tenant binding, contextual access inheritance, guardrail enforcement
- Graceful degradation: continue partial workflows when agents fail; no rigid coupling
- Composability over monoliths: modular, versioned, testable agent units
- Governance embedded day one: not bolted on post-deployment
- Decision-first mindset: measure decision quality, not just task completion

## AgentOps (Lifecycle Management) Checklist
- [ ] CI/CD pipelines with prompt output testing and tool integration validation
- [ ] Prompt versioning with rollback support
- [ ] Cost-performance telemetry dashboard (latency, accuracy, token cost)
- [ ] Feedback loops triggering retraining or prompt tuning
- [ ] Improvement register for institutionalized learning
- [ ] Agent retirement criteria defined
- [ ] Sandbox testing before production prompt changes

## Multi-Tenancy Architecture Checklist
- [ ] Tenant-aware memory, config, and identity per agent
- [ ] RBAC + IAM scoping enforced per tenant
- [ ] Unified observability layer with telemetry tagged by tenant
- [ ] Centralized policy engine with config-based capability toggling
- [ ] Agent capabilities exposed as governed APIs

## Trust & Governance Checklist
- [ ] Runtime guardrails: rate controls, resource boundaries, decision scoring
- [ ] Human-in-the-loop triggers at defined risk thresholds
- [ ] Structured telemetry: logs, traces, reasoning summaries
- [ ] Drift detection for behavioral deviations
- [ ] Reflective agents monitoring other agents for anomalies
- [ ] Governance board with incident response protocols
- [ ] Explainable decision trails linked to KPIs

## AWS Service Selection Guide
| Need | Service |
|---|---|
| Foundation model reasoning | Amazon Bedrock |
| Event routing / agent messaging | Amazon EventBridge + Pipes |
| Stateful multi-agent coordination | AWS Step Functions |
| Tenant identity management | Amazon Cognito |
| Fine-grained agent permissions | AWS IAM |
| Dynamic config per tenant/env | AWS AppConfig |
| Agent memory / state | Amazon DynamoDB |
| Prompt libraries / artifacts | Amazon S3 |
| Shared agent file system | Amazon EFS |
| Distributed tracing | AWS X-Ray |
| Performance monitoring | Amazon CloudWatch |
| Audit trails | AWS CloudTrail |
| Anomaly / threat detection | Amazon GuardDuty + AWS Config |
| Cross-account governance | AWS Organizations + SCPs |
| Capability sharing across accounts | AWS RAM |
| CI/CD for agent deployment | AWS CodePipeline + AWS CDK |
| Custom model fine-tuning | Amazon SageMaker AI |
| KPI visualization | Amazon QuickSight |
| External agent API monetization | Amazon API Gateway + AWS Marketplace |

## ROI / Success Metric Framework
**Immediate value metrics:**
- Cost per decision vs. human equivalent
- Time compression (cycle acceleration)
- Error reduction rate

**Decision-quality KPIs:**
- Decision quality (personalization, nuance, policy alignment)
- Time-to-action (latency, adaptiveness)
- Cognitive offload (manual effort reduction)

**Long-term growth multipliers:**
- Capability stacking (vertical domain solutions)
- Network effects (multi-agent coordination compounding)
- Market extension (externally monetizable agent services)

## Anti-Patterns to Avoid
- Starting with model capabilities, then retrofitting use cases
- Building monolithic agents that can't be composed
- Deploying agents without verifiable identity or scoped permissions
- Treating governance as a post-deployment concern
- Measuring only task completion, not decision quality
- Siloed agent deployments without interoperability standards
- Skipping prompt versioning and rollback mechanisms
- Allowing inter-agent LLM token costs without ROI justification

## Interoperability Protocols
- **A2A (Agent2Agent)** – Peer-level negotiation, task ownership, context sharing
- **MCP (Model Context Protocol)** – Shared schemas for context exchange, API invocation, state management

## Change Management Checklist
- [ ] Position agents as teammates, not replacements
- [ ] Role-based training (engineers, PMs, compliance, domain leads)
- [ ] Centers of excellence with reusable asset libraries
- [ ] Executive sponsorship tied to strategic ROI
- [ ] Cross-functional governance committee (technical + business)
- [ ] Defined agent escalation and human handoff protocols
- [ ] Regular retrospectives on agent performance and adoption


---

<!-- Source: writing-best-practices-rag.pdf -->

## RAG Source Document Anti-Patterns (Root Causes of Poor Retrieval)

- **Unstructured formatting** — no headings/subheadings, metadata absent; context extraction fails
- **Informal/inconsistent language** — undefined abbreviations, inconsistent terminology confuse embedding models
- **Verbosity and redundancy** — repeated content dilutes semantic signal; contradictory docs cause conflicting retrievals
- **Ambiguous terms** — multi-meaning phrases cause misaligned chunk retrieval
- **Graphics and hyperlink injection** — URLs/image refs consume retrieval token budget; downstream paragraphs truncated
- **Missing domain context** — specialized concepts without definitions cause out-of-domain hallucinations
- **Large monolithic documents** — multiple subtopics in one file degrade indexing precision and tagging

---

## RAG Document Optimization Best Practices (Checklist)

- [ ] **Use clear headings/subheadings** — enables structural navigation during retrieval
- [ ] **Sequential numbering** — no skipped numbers in lists; maintains coherence in multi-step content
- [ ] **Add list transitions** — use bridging phrases (e.g., "After step 2, do…") to guide LLM through sequences
- [ ] **Replace all tables** — convert to flat-level syntax or multi-level bulleted lists (left-to-right reading eliminates 2D parsing failures)
- [ ] **Preprocess images** — reduce resolution, remove redundant images, describe graphical content in text
- [ ] **Add session starters** — prepend "If you are looking to X, follow the steps below…" to high-query topics; boosts semantic match score
- [ ] **Add per-section summaries** — brief summary after each heading increases semantic coverage and improves embedding similarity accuracy
- [ ] **Disambiguate content** — one topic per chunk; eliminate multi-meaning terms or define them explicitly
- [ ] **Define all abbreviations and enterprise terms** — LLMs lack enterprise-specific context; undefined terms cause hallucinations
- [ ] **Split large documents** — decompose monolithic docs into self-contained, clearly titled smaller docs for efficient indexing and tagging

---

## Design Principles for RAG Content Architecture

- **Context engineering** — optimizing source content is the most direct lever for improving LLM internal task representation
- **Flat-level syntax preference** — hierarchical tables require 2D comprehension; flat lists align with sequential token processing
- **Self-contained chunks** — each document/section must be independently meaningful without external reference
- **Semantic density** — maximize meaningful tokens per chunk; minimize decorative, redundant, or non-textual content
- **Dual-audience documents** — when docs serve both humans and LLMs, section summaries and text-described graphics are required

---

## AWS Service Recommendations for RAG

| Use Case | AWS Service |
|---|---|
| Foundation model access / RAG orchestration | **Amazon Bedrock** (Knowledge Bases, multi-model API) |
| Vector storage + semantic search | **Amazon OpenSearch Service** (HNSW/KNN indexing) |
| Intelligent enterprise search | **Amazon Kendra** |
| Model experimentation and fine-tuning | **Amazon SageMaker AI** |

- **Amazon Bedrock Knowledge Bases** — preferred for managed RAG pipelines with built-in chunking and embedding
- **OpenSearch Service** — use when you need custom HNSW/KNN/LSH retrieval strategies or hybrid keyword+semantic search
- **Kendra** — use for enterprise document search with native connectors; weaker for custom embedding control

---

## Retrieval Strategy Selection (Semantic Search)

- **HNSW** — graph-based; best for large-scale approximate nearest-neighbor with low latency
- **KNN** — exact nearest-neighbor; use when recall precision outweighs speed requirements
- **Cosine similarity** — default for text embeddings; measures directional similarity in high-dimensional space
- **LSH** — approximate search; use for very high-dimensional spaces where speed > precision

---

## Agentic RAG Architecture Notes

- In **agentic RAG**, one or more LLMs reason over requests *before* RAG execution — source doc quality propagates through all reasoning steps
- **Context engineering** is the discipline of optimizing the full context delivery pipeline; becomes critical as RAG architectures gain multi-step reasoning layers
- Document-level optimization remains the highest-leverage, lowest-cost improvement in complex agentic pipelines

---

## Document Audit / Remediation Workflow

1. Audit existing knowledge base — flag docs with tables, undefined abbreviations, large monoliths, embedded graphics/links
2. Prioritize by access frequency and business criticality
3. Engage SMEs to restructure with headings, summaries, and definitions
4. Establish authoring templates/guidelines for new documents
5. Consider generative AI tooling to automate restructuring at scale
