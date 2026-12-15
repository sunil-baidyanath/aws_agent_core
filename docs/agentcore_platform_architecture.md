# Agentic Enterprise Reference Architecture
Architecture convergence, capability evolution, and key decisions

Introduce AI Gateway, Security & Governance, and AgentOps as cross-cutting architecture capabilities.

This aligns with AWS's published composable AgentCore architecture patterns while allowing the client to preserve existing implementations.

Transition horizons (capability milestones, not fixed delivery commitments):

Immediate: Standardize and integrate what exists.
Near-term: Establish reusable enterprise capabilities.
Mid-term: Industrialize and automate.
Long-term: Enable adaptive, federated enterprise operations.

## 1. Channel Layer

Purpose: Provide consistent access to agents across enterprise channels.

### Capability evolution
Horizon	Required capabilities
Immediate	Existing channel integration, authentication, session management, streaming
Near-term	Standard channel APIs, unified identity context, feedback capture
Mid-term	Omnichannel continuity, event-driven interactions, channel analytics
Long-term	Context-aware, proactive and multimodal interactions

### Architecture guidance
**Principle**: Channel-independent agent architecture.
**Approach**: Decouple channel interfaces from agent execution.
**Decisions**: Direct runtime access vs centralized API; shared vs channel-specific sessions.
**Artifacts**: Channel integration pattern, API contracts, identity propagation design.

**AWS options:** API Gateway, AppSync, Cognito, Amplify, EventBridge.

Reference: AWS's Fullstack AgentCore Solution Template (FAST) implements a React frontend, Cognito authentication, AgentCore Runtime, and API Gateway.

**Key concerns:** Session continuity, authentication, streaming latency, authorization context.

### Questions:

1. Which channels already consume agents?
2. Is there a common entry point?
3. How is user identity propagated to agents and tools?
4. Are channels independently implementing agent integration?

## 2. Agent Experience Layer

Purpose: Enable agent discovery, interaction, configuration, and consumption.

This layer should represent the consumer and developer experience, not agent reasoning.

### Capability evolution
Horizon	Required capabilities
Immediate	Existing agent interfaces, basic discovery, agent metadata
Near-term	Unified catalog, agent onboarding, configuration, feedback
Mid-term	Self-service marketplace, agent composition, usage analytics
Long-term	Personalized agent discovery and intelligent agent recommendations

### Architecture guidance
**Principle**: Discover and reuse before building.
**Approach**: Federated agent implementations with centralized logical discovery.
**Decisions**: Central registry vs federated registries; marketplace vs developer portal.
**Artifacts**: Agent metadata schema, discovery API, marketplace capability model.

AWS options: Backstage on AWS, Amplify, API Gateway, DynamoDB, OpenSearch; AWS Agent Registry where appropriate.

Example: A business team discovers an approved procurement agent, reviews its capabilities and permissions, and requests access.

**Key concerns:** Duplicate agents, ownership, lifecycle status, discoverability, marketplace governance.

### Questions:

1. What registries or catalogs already exist?
2. Can teams discover agents built by other teams?
3. What metadata is available?
4. Who owns agent onboarding and lifecycle management?

## 3. Agent Orchestration Layer

Purpose: Manage agent execution, reasoning, collaboration, state, and workflow coordination.

This should receive significant attention on Day 1.

### Capability evolution
Horizon	Required capabilities
Immediate	Approved frameworks, AgentCore runtime patterns, execution controls
Near-term	Standard orchestration patterns, memory, checkpoints, HITL
Mid-term	Multi-agent coordination, durable workflows, cross-platform delegation
Long-term	Dynamic orchestration, adaptive routing, federated agent collaboration

### Architecture guidance

**Principles**

Framework flexibility with common execution contracts.
Prefer deterministic workflows where possible.
Separate orchestration logic from runtime infrastructure.

**Architecture decisions**

Strands vs LangGraph vs other frameworks.
AgentCore Runtime vs EKS/ECS.
AgentCore Harness vs custom agent loops.
Agent orchestration vs business workflow orchestration.
Centralized vs federated agent execution.

**Design artifacts**

Framework selection matrix
Agent execution reference patterns
Runtime deployment architecture
State and memory architecture
Multi-agent interaction contracts

AWS options: AgentCore Runtime, AgentCore Harness, Strands Agents, LangGraph, Step Functions, AgentCore Memory.

AgentCore supports multiple frameworks and models. Its managed Harness also offers an alternative to implementing the agent execution loop independently.

Example: An incident-resolution agent uses Strands on AgentCore Runtime, with Step Functions managing durable approval and remediation steps.

**Key concerns**

Framework proliferation
Agent execution loops
Context and state management
Long-running transactions
Recovery and compensation
Cross-agent authorization
Runtime cost and scalability

### Questions:

1. Which frameworks and runtimes are already deployed?
2. Are orchestration patterns standardized?
3. How are long-running agents handled?
4. What is the strategy for memory and checkpoints?
5. Which workloads genuinely require multi-agent orchestration?

## 4. Skills Layer

Purpose: Package reusable domain knowledge, procedures, and agent capabilities.

### Capability evolution
Horizon	Required capabilities
Immediate	Skill definition, packaging conventions, existing skill inventory
Near-term	Skill templates, versioning, dependency management, shared library
Mid-term	Automated discovery, testing, certification, composition
Long-term	Context-driven skill selection and continuous optimization

### Architecture guidance
**Principle**: Skills should be portable, composable, versioned, and independently testable.
**Approach**: Standard skill packages with explicit metadata and dependencies.
**Decisions**: Instruction-based vs executable skills; framework-specific vs framework-neutral packaging.
**Artifacts**: Skill specification, package template, dependency schema, validation checklist.

AWS options: S3, CodeCommit alternatives such as GitHub, CodeArtifact, AgentCore Harness skill integrations.

AgentCore Harness supports attaching skills from Git, S3, and curated catalogs.

Example: An incident-diagnosis skill packages investigation instructions, telemetry tool references, expected outputs, and evaluation cases.

**Key concerns:** Skill trust, executable code, version compatibility, prompt injection, duplicated functionality.

### Questions:

1. What constitutes a skill today?
2. Are teams using a common skill specification?
3. Can skills be reused across frameworks?
4. How are skills versioned, tested, and approved?
5. Where should the boundary between a skill and a tool sit?

## 5. Knowledgebase / Tools Layer

Purpose: Provide governed access to enterprise knowledge, data, APIs, and executable functions.

This layer is especially important because it connects the agent ecosystem to actual business capabilities.

### Capability evolution
Horizon	Required capabilities
Immediate	Existing tool inventory, API contracts, MCP integration, RAG patterns
Near-term	AgentCore Gateway, tool discovery, authorization, reusable connectors
Mid-term	Federated tool catalogs, semantic discovery, standardized knowledge access
Long-term	Policy-aware dynamic tool selection and optimized knowledge retrieval

### Architecture guidance

**Principles**

Reuse existing enterprise APIs.
Standardize tool contracts.
Enforce authorization at execution.
Keep enterprise data within appropriate ownership boundaries.

**Decisions**

Direct tools vs AgentCore Gateway.
MCP vs existing REST/API integration.
Centralized vs federated tool gateways.
Shared knowledge stores vs domain-specific RAG.
Agent memory vs enterprise knowledge.

**Artifacts**

Tool contract specification
MCP integration patterns
Tool authorization matrix
Knowledge access architecture
Tool catalog metadata model

AWS options: AgentCore Gateway, AgentCore Identity, AgentCore Policy, Lambda, API Gateway, Bedrock Knowledge Bases, OpenSearch, S3.

Validated AWS implementation: AWS demonstrates a multi-account pattern in which business units retain their data and MCP services while a central AgentCore Gateway provides unified tool discovery and invocation.

**Key concerns**

Tool permission escalation
Data leakage
MCP server trust
API rate limits
Tool versioning
Retrieval quality
Knowledge freshness

### Questions:

1. How many tools and MCP servers already exist?
2. re existing APIs being duplicated as agent tools?
3. Is AgentCore Gateway already implemented?
4. How is tool authorization enforced?
5. How is knowledge access restricted by user permissions?
6. Are tool catalogs centralized or domain-owned?

## 6. Enterprise Systems Layer

Purpose: Connect agents to enterprise applications, data platforms, workflows, and operational systems.

### Capability evolution
Horizon	Required capabilities
Immediate	Existing integration inventory, approved connectivity patterns
Near-term	Standard connectors, delegated identity, secure cross-account access
Mid-term	Event-driven integration, cross-cloud interoperability, shared integration services
Long-term	Agent-enabled enterprise workflows and cross-domain automation

### Architecture guidance
**Principle**: Agents consume governed enterprise capabilities rather than bypassing established integration controls.
**Approach**: API-first, event-driven where appropriate, federated integration.
**Decisions**: Direct integration vs enterprise integration platform; synchronous vs asynchronous; delegated vs service identity.
**Artifacts**: Enterprise integration architecture, system access matrix, identity delegation design.

AWS options: API Gateway, EventBridge, Step Functions, Lambda, PrivateLink, Transit Gateway.

Example: A procurement agent reads supplier information from SAP, retrieves contracts from SharePoint, and submits an approval through ServiceNow.

AWS documents hub-and-spoke architectures for multi-account generative AI environments using Transit Gateway and PrivateLink.

**Key concerns:** System-of-record integrity, transaction boundaries, auditability, cross-cloud networking, data residency.

### Questions:

1. Which enterprise systems are already agent-enabled?
2. What existing integration investments should be reused?
3. How are agent actions attributed to users?
4. Which transactions require human approval?
5. How are Azure-hosted agents and services integrated?

## 7. Cross-Cutting Architecture: AI Gateway

I would treat this as a separate, high-priority architecture discussion rather than another vertical layer.

Crucially, distinguish two gateways.

	AI / Model Gateway	AgentCore Gateway
Primary purpose	Govern model inference	Govern agent-to-tool access
Routing	Model/provider routing	Tool discovery and invocation
Security	Model access, credentials, guardrails	Tool identity, authorization, policies
Cost	Tokens, model usage, inference cost	Tool invocation and integration cost
Integration	Bedrock, Azure OpenAI, other providers	APIs, Lambda, MCP servers
Technology	LiteLLM, custom gateway, Bedrock capabilities	AgentCore Gateway

AWS has published a multi-provider Generative AI Gateway reference architecture using LiteLLM alongside Bedrock and SageMaker AI.

### AI Gateway capability evolution
Horizon	Capabilities
Immediate	Model inventory, unified access, authentication, usage logging
Near-term	Routing policies, quotas, token accounting, guardrails
Mid-term	Multi-provider routing, failover, chargeback, model evaluation
Long-term	Quality/cost-aware adaptive routing and automated optimization

### Key architectural decisions
Single enterprise gateway or federated gateways?
Bedrock-native access vs LiteLLM-based abstraction?
Mandatory gateway for all model calls?
How will Azure and other providers be integrated?
Where will policy enforcement occur?
How will model fallback affect quality, compliance, and data residency?

Key design artifacts
AI Gateway reference architecture
Model/provider routing policy
Authentication and authorization flow
Model catalog and approval model
Token/cost attribution schema
Resilience and failover design

### Questions:
Is an AI Gateway already operational?
Which providers and models are supported?
Are applications bypassing the gateway?
Is routing static, policy-driven, or dynamic?
Can usage and costs be attributed to agents and business units?
How are model versions and provider changes governed?

Recommendation: Prioritize consistent model access, policy enforcement, and usage visibility before introducing sophisticated dynamic routing.

AWS's published LLM gateway resilience patterns provide practical implementations for throttling, failover, and multi-model routing.

## 8. Cross-Cutting: Governance, Security & AgentOps

These capabilities should be introduced from the immediate transition state.

Capability	Immediate	Near-term	Mid/Long-term
Identity	Agent/user identity, least privilege	Delegated authorization	Federated identity
Governance	Ownership, metadata, approval baseline	Policy-as-code, lineage	Continuous compliance
Evaluation	Basic functional and quality tests	Standard evaluation suites	Continuous evaluation
Observability	Logs, traces, latency, token usage	Unified AgentOps dashboards	Predictive optimization
Reliability	Timeouts, retries, execution limits	SLOs, recovery patterns	Adaptive resilience
Cost	Usage attribution	Budgets, chargeback	Automated optimization
Lifecycle	Versioning and deployment records	Promotion gates, rollback	Automated lifecycle management

AWS options: AgentCore Identity, Policy, Evaluations, Observability, CloudWatch, CloudTrail, Bedrock Guardrails, IAM, KMS.

AWS documents AgentCore observability with CloudWatch and AWS Distro for OpenTelemetry, including instrumentation for agents hosted outside AgentCore.

### Questions:
Can an agent execution be traced across model calls, skills, tools, and enterprise systems?
Who approves production deployment?
Are evaluation thresholds standardized?
Can agents be stopped or rolled back?
Is cost visible per agent, execution, and business unit?
Are governance controls enforced consistently across AWS and Azure?

## 9. Suggested Capability Priorities

These are initial hypotheses, not assessments of the client's actual maturity.

Scores: 1–5, with 5 indicating highest value or complexity.

Capability	Value	Complexity	Initial priority
Reference architecture and contracts	5	2	P0
AI Gateway standardization	5	4	P0
AgentCore runtime patterns	5	3	P0
Agent identity and authorization	5	4	P0
Tool/MCP integration standards	5	3	P0
Common observability	5	3	P0
Agent NFR baseline	5	2	P0
Skill packaging standard	4	2	P1
Agent and tool registry	5	4	P1
Evaluation framework	5	3	P1
Golden-path templates	4	3	P1
Multi-agent orchestration	4	4	P2
Cross-cloud agent federation	4	5	P2
Dynamic model routing	3	5	P2

Priority must ultimately reflect current implementation status, dependencies, and business demand.

## 10. Recommended Day 1 Discussion Flow: 120 Minutes

Given the time constraint, I would not review all six layers with equal depth.

Time	Discussion	Focus
0–15 min	Current-state architecture	Existing implementations, gaps, overlaps
15–45 min	Core agent architecture	Orchestration, runtime, skills, tools
45–75 min	AI Gateway and integration	Model routing, AgentCore Gateway, identity
75–95 min	Governance and AgentOps foundations	Security, observability, NFRs
95–110 min	Capability evolution	Immediate vs near/mid/long-term
110–120 min	Decisions and actions	Agreement, open questions, owners

Use the Channel, Experience, and Enterprise Systems layers primarily to validate integration boundaries. Reserve deeper discussion for areas with unresolved decisions.

Four artifacts to capture live
Architecture convergence map: Existing components mapped to the six layers and cross-cutting capabilities.
Capability evolution matrix: Current status, target horizon, value, complexity, dependencies.
Architecture decision register: Agreed standards, alternatives, exceptions, unresolved decisions.
Action register: Validations, PoCs, owners, and next steps.
AWS Implementations Worth Bringing to the Workshop

These are published AWS implementation guides and reference solutions, not independently verified production deployments at named customers.

Reference	What it validates
Building an Agentic AI Platform on Amazon Bedrock AgentCore	Enterprise platform composition and AgentCore-based architecture
Pluggable Agentic AI Framework	Composable, layered architecture
Multi-Provider Generative AI Gateway	Enterprise AI Gateway and model-provider abstraction
Multi-Account AgentCore Gateway and MCP	Federated tool integration and security
Fullstack AgentCore Solution Template	Deployable end-to-end agent application foundation
My architectural recommendation

Prioritize convergence around five foundational contracts:

Agent contract: Identity, purpose, capabilities, metadata, execution boundaries.
Model access contract: AI Gateway, routing, policies, usage, cost.
Tool/skill contract: Interfaces, permissions, packaging, versioning, discovery.
Execution contract: Runtime, orchestration, state, recovery, interoperability.
Operational contract: Security, evaluation, telemetry, SLOs, auditability.

These contracts allow existing teams to retain their investments while progressively converging toward a common enterprise architecture.
