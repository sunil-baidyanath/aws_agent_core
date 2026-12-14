## Overview

The architecture is directionally sound because it recognizes three things many AI platforms miss:
 - Centralized control plane across clouds.
 - Delegated user identity propagation instead of shared service accounts.
 - Separation of application, control plane, and execution runtimes.

However, if this is intended to become an enterprise AI gateway serving hundreds of agents, MCP tools, multiple model providers, and regulated workloads, there are several critical gaps we must address before issuing an RFP.

## Executive Assessment

Current architecture is effectively:

Apps -> Shared AI Control Plane --> Agent Runtime / Gateway --> Models + Tools


This is a good start, but the architecture is missing several capabilities required for:
 - multi-agent governance
 - enterprise security
 - model portability
 - cost management
 - observability
 - agent trust and auditability

The current design scores strongly for domains such as Identity, Routing, Security but it needs to do more for Governance, Observability, Agent operations, FinOps, and Compliance. 

It currently looks more like an LLM gateway architecture, and not yet a true Agent Gateway and AI Operating Platform.

## Major Missing Architectural Components

### 1. Agent Identity Layer (Critical)

The current identity components such as Entra ID, OAuth/OIDC, User claims handle human identity but not agent identity.

We need to add specifics for agent identity 

Agent Identity

Every agent should have:
 - Agent ID
 - Runtime identity
 - Agent certificate
 - Agent-to-agent trust

Example:

User --> Claims --> Planning Agent --> Procurement Agent --> SAP MCP Tool


The SAP system should know:

{
  "user":"sunil",
  "agent":"procurement-agent",
  "tenant":"enterprise",
  "session":"xyz"
}


not simply:

{
  "service":"gateway"
}


Related concepts:

 - Agentic IAM
 - Workload identity federation
 - SPIFFE/SPIRE
 - OAuth Token Exchange (RFC 8693)
 - Agent service principals


### 2. Policy Decision Point / Policy Enforcement Point Separation

Current design puts Auth, Policy, Routing, and Skills under TrueFoundry.

We should consider separating them because they evolve on different scale and pathways.
For example, governance evolves faster than routing.
And we don't want these coded in TrueFoundry policies.

Recommended:

PEP (Policy Enforcement Point) (AI Gateway) --> PDP (Policy Decision Point) (OPA / Cedar) --> Decision

Examples:

Can Claude access Salesforce?

Can GPT-4o access SAP?

Can an agent summarize HR files?

Can a contractor invoke finance tools?

Consider these:

OPA
Rego
AWS Cedar
Verified Permissions

### 3. AI Observability Fabric (Critical)

This is critical for effective enterprise adoption.

Need visibility into:

Prompt
Tool call
MCP invocation
Model response
Latency
Cost
Failure
Feedback


The current architecture doesn't show this.

Add:
 - OpenTelemetry
 - Langfuse
 - Arize
 - Phoenix
 - Datadog
 - Grafana
 - Azure Monitor

to capture agent traces

Example:

User Question → Planner Agent → Search Agent → SAP MCP → Claude → Response

Single trace ID across entire workflow.

### 4. Model Registry and Routing Intelligence

Current architecture shows:

Gateway → LLM endpoint

We need a model abstraction layer to support multiple models such as:
 - GPT-4o
 - Claude Sonnet
 - Claude Opus
 - Gemini
 - Llama
 - Mistral
 - Bedrock models
 - Azure OpenAI

that can be invoked with dynamic routing.

For example, we can have policies for using more suitable moddel for a given type of tasks:

 - Classification: GPT-4o Mini
 - Coding: Claude Sonnet
 - Research: GPT-5
 - Sensitive data: Private Llama

Relevant concepts:
 - AI Router
 - Semantic Router
 - Cost-aware routing
 - SLA-aware routing

### 5. RAG and Knowledge Governance Layer

The current architecture doesn't include this.

We need governance over the entire knowledge cycle:

Knowledge Sources --> Indexing --> Vector Store --> Permission sync --> Retrieval layer


Critical requirement: Access permissions must carry into retrieval.

Examples:

Azure AI Search
Pinecone
Weaviate
OpenSearch
pgvector

Need:

ACL-aware retrieval

A user should never retrieve information they can't normally access.

### 6. Prompt Governance Layer

Prisma AIRS is good mention here. However, we need to also include Prompt registry

to support:
 - Prompt versions
 - Prompt approval
 - Prompt testing
 - Prompt rollback
 - Prompt ownership

Relevant concepts:
 - Prompt management
 - Prompt versioning
 - Evaluation pipelines

### 7. AI FinOps Layer

This is super crtical for enterprise scale adoption to manage the cost.

We need Cost by:
 - Business unit
 - Application
 - Agent
 - User
 - Model
 - Tool


Example:

Finance Agent
$18,000/month

Sales Agent
$4,000/month


Gateway should support:
 - Token accounting
 - Cost allocation
 - Budget enforcement
 - Quota management

### 8. Evaluation Framework (Critical)

The current architecture lacks model quality assurance.

We need following evals before agents are promoted:
 - Offline evals
 - Online evals
 - Red-team testing
 - Regression testing

Look for:
 - LangSmith
 - Arize
 - DeepEval
 - Promptfoo
 - OpenAI Evals

### 9. Agent Lifecycle Management

Most organizations eventually need and end-to-end agent lifecycle:
 - Develop
 - Certify
 - Deploy
 - Monitor
 - Retire

An AI gateway should support:
 - agent catalog
 - agent registration
 - version control
 - deployment promotion

Otherwise the environment becomes agent sprawl.

### 10. Secrets and Credential Vaulting

Current flow:

Agent → Tool → MCP

Needs:
 - HashiCorp Vault
 - AWS Secrets Manager
 - Azure Key Vault

We must absolutely avoid:
 - embedded tool credentials
 - static API keys

All tool access should occur through delegated identity or vault-issued ephemeral tokens.

## Recommended Future-State Reference Architecture

![alt text](agentcore_platform_architecture.png)

## RFP Evaluation Approach

Structure the vendor response across 12 domains.

 - Area	WeightIdentity & Security	15%
 - Policy & Governance	15%
 - Multi-Cloud Architecture	10%
 - Agent Framework Support	10%
 - MCP Support	10%
 - Observability	10%
 - Compliance	10%
 - Scalability	5%
 - FinOps	5%
 - Evaluation	5%
 - Operations	3%
 - Vendor Viability	2%
 - Critical RFP Questions
 - Identity

### Key questions to ask:
 - Support for OAuth2 Token Exchange (RFC 8693)?
 - End-user identity propagation?
 - Agent identity propagation?
 - Support for Entra workload identity federation?
 - Support for SPIFFE/SPIRE?

Mandatory.

### Questions for MCP Support:
 - Native MCP server support?
 - Dynamic MCP discovery?
 - MCP authorization?
 - Tool-level authorization?
 - Audit logging for MCP calls?

Note: Many vendors claim MCP support but only proxy HTTP calls.

### Routing questions:
 - Model routing by cost?
 - Routing by latency?
 - Routing by policy?
 - Geo-based routing?
 - Region residency controls?


### Governance questions:
 - OPA support?
 - Cedar support?
 - Custom policy engine support?
 - Attribute-based access control?
 - Risk-based policy evaluation?

### Security questions:
 - Prompt injection prevention?
 - Data exfiltration detection?
 - Cross-agent isolation?
 - Jailbreak detection?
 - Real-time DLP?

### Observability questions:
 - OpenTelemetry native?
 - Distributed traces?
 - Agent traces?
 - Tool traces?
 - Model traces?
 - Token traces?

No gateway should be selected without OTel support.

### Compliance questions:
 - SOC2 Type II
 - ISO 27001
 - FedRAMP
 - GDPR
 - AI Act readiness

### Demosntrate Operational Scale

Ask vendors to demonstrate:
 - 1M+ prompts/day
 - 1,000 agents
 - 10,000 tool invocations/min
 - active-active multi-region
 - RTO < 1 hour
 - RPO < 15 minutes

## Key Architectural Recommendation

Introduce an explicit Agent Governance Layer between applications and runtimes.

Modernize the current architecture that looks like a secure LLM gateway.

Future enterprise architectures are becoming:

Identity --> Agent Governance --> Policy --> Routing --> Agents --> Tools --> Models

The kep aspect of the architecture is to prove governance of agents, tools, identities, prompts, and models as first-class entities, not merely API routing to LLMs. 

This distinction will determine whether the platform scales to hundreds of enterprise agents or becomes another model proxy that must be replaced in 18-24 months.

![alt text](agentic_enterprise.drawio.png)