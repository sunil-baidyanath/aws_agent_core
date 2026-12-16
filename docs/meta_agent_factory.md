# Enterprise Agent Engineering Methodology: From Business Intent to Governed, Production-Ready Agents

For a greenfield Agent Factory, start with the end-to-end engineering lifecycle, not the factory's individual meta-agents.

The client should first understand how a business requirement becomes a production agent, what artifacts are produced, where decisions are made, and which controls are mandatory. We can then introduce the Agent Factory as the mechanism for progressively automating that lifecycle.

**Recommended design philosophy:**

Agent Factory = AI-assisted software engineering + reusable agent architecture + automated evaluation + policy-driven deployment + continuous AgentOps.

The factory should generate more than agent code. Its output is a versioned, governed, tested, deployable, and observable Agent Product.

## Part 1. Agent Engineering Methodology

### 1. Define the Agent Factory's Operating Contract

**Input: Agent Development Request**

Several entry points are possible.

| Input mechanism |	Suitable for	| Recommendation |
|-------------------------|----------------------------|---------------------------------|
| Jira Epic/Story	| Enterprise development teams	| Preferred initial entry point |
| ServiceNow request	| Business users and governed intake	| Good enterprise alternative| 
| Self-service portal	| Broad agent democratization	| Target-state experience |
| Git-based YAML specification	| Platform engineering teams	| Canonical machine-readable contract |
| Natural-language synopsis	| Business users	| Supported through requirements refinement |
| API-based request	| Automated systems	| Later-stage integration |

**Recommended approach:** Jira + Agent Specification

Use Jira as the workflow and accountability system, but not as the sole technical specification.

The preferred pattern is:

Jira request → Structured Agent Specification → Version-controlled implementation

This separates business demand management from engineering artifacts.

A Jira request should capture:

- Business objective and expected value
- Agent synopsis
- Business and technical owners
- Intended users
- Inputs and expected outputs
- Required enterprise systems
- Autonomy level and permitted actions
- Data classification
- Success criteria
- Operational requirements

The Requirements Meta-Agent transforms this into a structured specification, identifies missing information, and requests clarification.

Example input

Jira: AGENT-1024

Build an IT Incident Resolution Agent that investigates ServiceNow incidents, analyzes CloudWatch telemetry, identifies probable root causes, recommends remediation, and executes approved remediation actions.

Expected outcome:

- Reduce mean time to resolution.
- Improve diagnosis consistency.
- Maintain approval for production changes.
- Capture complete execution evidence.

The factory should not start coding until this request has passed minimum intake validation.

### 2. End-to-End Agent Engineering Pipeline

Recommended **nine engineering stages**, with explicit deliverables and quality gates.

|Stage	| Engineering activity	| Factory responsibility	| Primary output	| Gate |
|-------------|------------------------------------------------|----------------|------------------------------|------------------------|
| 1. Intake	| Capture business intent	| Requirements Agent	| Validated agent synopsis	| G1: Intake accepted |
| 2. Discover & Reuse	| Find existing agents, skills, tools	| Discovery Agent |	Reuse assessment |	G2: Build/reuse decision |
| 3. Architect	| Define agent composition and execution	| Architecture Agent	| Agent architecture specification |	G3: Design approved |
| 4. Engineer	| Generate agent, skills, tools, tests	| Builder Agent	| Versioned source repository	| G4: Build validated |
| 5. Evaluate	| Functional, quality, security, performance tests	| Evaluation Agent	| Evaluation evidence |	G5: Quality thresholds met |
| 6. Govern	| Validate risk, security, compliance, lineage	| Governance Agent |	Governance evidence package	| G6: Promotion authorized |
| 7. Deploy	| Provision and release	| Deployment Agent	| Deployed agent version	| G7: Deployment verified |
| 8. Operate	| Monitor health, cost, quality	| Operations Agent	| AgentOps dashboards and alerts	| G8: Operational acceptance |
| 9. Evolve	| Improve, re-evaluate, retire	| Optimization Agent	| Change requests and new versions	| Continuous review |

**Three important rules**

1. Meta-agents propose and prepare; deterministic systems enforce.

For example, a Governance Agent can assess evidence, but production authorization should be enforced through approved policy engines and human approval workflows.

2. Every stage produces durable, versioned artifacts.

The factory must be resumable, auditable, and capable of reproducing a release.

3. The pipeline is not necessarily fully autonomous.

Initially, humans may perform several steps. The objective is to automate incrementally without weakening controls.

3. Factory Meta-Agent Architecture

Rather than implementing nine independent agents immediately, I recommend a Factory Orchestrator coordinating specialized meta-agents.

**The orchestrator owns:**

- Workflow state
- Stage transitions
- Artifact references
- Retry and recovery
- Human approval checkpoints
- Execution budgets
- Audit correlation

**Proposed Meta-Agent Responsibilities**

| Meta-agent	| Responsibilities |	Inputs	| Outputs |
|---------------------|-------------------------------------------------------------------|---------------------------|---------------------------------|
| Requirements Agent	| Refine synopsis, identify ambiguities, derive acceptance criteria	| Jira request	| Agent requirements specification |
| Discovery Agent	| Search existing assets and assess reuse	| Requirements, registry	| Reuse recommendations |
| Architecture Agent |	Select composition, framework, runtime, tools, memory, execution pattern	| Requirements, standards	| Architecture specification |
| Builder Agent	| Generate code, configuration, prompts, adapters, documentation	| Architecture specification	| Implementation repository |
| Evaluation Agent |	Generate tests, execute evaluations, analyze failures	| Code, requirements, test data	| Evaluation report |
| Governance Agent |	Check metadata, policies, risk, evidence, approvals	| All artifacts	| Compliance assessment |
| Deployment Agent |	Prepare IaC, release manifests, deployment requests	| Approved release	| Deployment records |
| Operations Agent	| Assess telemetry, health, quality, resource consumption	| Runtime telemetry	| Operational insights |
| Optimization Agent	| Recommend improvements and initiate controlled changes	| Evaluation and AgentOps data	| Change proposals |

**Recommended implementation approach**

*Start with four logical factory roles:*

- Requirements & Discovery
- Architecture & Engineering
- Evaluation & Governance
- Deployment & Operations

These may initially be workflows with limited AI-assisted steps.

*Split them into more specialized meta-agents only when complexity and throughput justify it.*

This reduces orchestration overhead, cost, and failure modes.

## Part 2. Double-Click on the Engineering Artifacts

### 4. Enterprise Agent Metamodel

The metamodel defines what an enterprise agent is and how its components relate.

It should be framework-neutral.

**Core entities**
| Entity	| Key attributes |
|------------------|------------------------------------------------------------|
| Agent Product	| ID, purpose, owner, version, lifecycle, business capability |
| Agent Definition | Instructions, goals, autonomy, capabilities, configuration |
| Skill	| Package, version, dependencies, instructions, tests |
| Tool	| Contract, endpoint, permissions, side effects, version |
| Model	| Provider, model ID, routing policy, approved versions |
| Knowledge Source |	Data owner, classification, retrieval policy |
| Workflow	| Steps, transitions, state, checkpoints, approvals |
| Runtime	| Framework, hosting, environment, scaling configuration |
| Policy	| Risk classification, authorization, guardrails |
| Evaluation |	Dataset, criteria, thresholds, results |
| Deployment	| Environment, artifact digest, release, endpoint |
| Execution	| Trace, identity, inputs/outputs references, actions, costs|

**Essential relationships**
1. Agent Product has one or more Agent Definitions.
2. Agent Definition uses Skills, Tools, Models, and Knowledge Sources.
3. Workflow coordinates Agents and deterministic activities.
4. Deployment references an immutable Agent Definition and its dependencies.
5. Execution references the deployed version and applicable policies.
6. Evaluation evidence is associated with the exact release candidate.

**Critical decision:** Establish a canonical agent specification before building a sophisticated registry or factory.

```Example specification
apiVersion: enterprise.agent/v1
kind: Agent

metadata:
  name: incident-resolution
  version: 1.0.0
  owner: it-operations

spec:
  objective: Diagnose and resolve IT incidents

  framework: strands
  runtime: agentcore

  executionPattern: plan-execute-validate

  skills:
    - incident-diagnosis:1.0
    - remediation-planning:1.0

  tools:
    - servicenow-read:2.1
    - cloudwatch-query:1.2
    - remediation-executor:1.0

  model:
    policy: enterprise-approved

  autonomy:
    level: supervised
    writeActionsRequireApproval: true

  governance:
    riskTier: high
    dataClassification: internal

  operations:
    tracing: enabled
    evaluationProfile: incident-resolution
```

The exact schema should evolve, but its key concepts should remain consistent across frameworks.

### 5. Agent Architecture and Composition Patterns

The Architecture Meta-Agent needs a catalog of approved design patterns.

Otherwise, it will generate inconsistent architectures for similar requirements.

**Agent Composition Patterns**
| Pattern |	Description	| Example |
|------------------|--------------------------------------------|------------------------|
| Single agent | One agent with instructions and tools	| Knowledge assistant |
| Agent + skills | Agent loads reusable task procedures	| Incident diagnosis |
| Agent + RAG |	Agent retrieves enterprise knowledge | Policy assistant |
| Agent + workflow |	Agent operates within a controlled process | Claims processing |
| Supervisor-worker |	Supervisor delegates to specialist agents	| Complex investigation |
| Event-driven agent |	Agent responds to enterprise events	| Incident triage |
| Federated agents | Agents collaborate across runtimes/clouds	AWS agent invoking | Azure agent |

Architecture Agent decision criteria

The agent should evaluate:

- Task complexity
- Required autonomy
- Number and type of tools
- State and memory requirements
- Transactional side effects
- Human approval requirements
- Latency and cost constraints
- Security classification
- Runtime and integration requirements

**Recommended default**

Single agent + reusable skills/tools + deterministic workflow where needed.

Do not default to multi-agent designs.

### 6. Execution and Orchestration Patterns

Distinguish three architectural responsibilities.

| Concern	| Purpose	| AWS implementation options |
|-------------------------------|-------------------------------------------|---------------------------------------|
| Agent reasoning orchestration	| Model/tool interaction and decision loops |	Strands, LangGraph, AgentCore Harness |
| Business workflow orchestration	| Durable processes, approvals, retries	| AWS Step Functions |
| Agent execution runtime	| Secure hosting, isolation, scaling	| AgentCore Runtime, ECS, EKS |

These are complementary rather than interchangeable.

**Recommended pattern catalog**

P1. Request-response: For short-lived, synchronous interactions.

P2. Plan-execute-validate: For tasks requiring planning and verification.

P3. Durable workflow: For long-running tasks and approval checkpoints.

P4. Supervisor-worker: For specialized multi-agent collaboration.

P5. Event-driven execution: For operational automation.

P6. Human-approved action: For sensitive or irreversible transactions.

P7. Federated agent invocation: For cross-platform collaboration.

Example: Incident Resolution
- EventBridge receives an incident event.
- Step Functions manages the business workflow.
- AgentCore Runtime executes the diagnosis agent.
- AgentCore Gateway exposes approved tools.
- The workflow pauses for remediation approval.
- A deterministic executor performs the authorized action.
- The agent validates the outcome.
- AgentOps records the execution.

This combines agentic reasoning with controlled enterprise execution.

### 7. Agent Engineering Standards and Golden Paths

The Builder Agent should not generate arbitrary projects.

It should select from approved golden paths.

**Initial golden paths**
| Golden path	| Core capabilities |
|--------------------|--------------------------------------------|
| Knowledge Agent |	RAG, retrieval, grounding, citations |
|Tool-Using Agent |	Tool contracts, identity, execution controls |
| Workflow Agent |	Durable state, approvals, recovery |
| Event-Driven Agent |	Event handling, idempotency, retries |

Each golden path should contain:

- Reference architecture
- Agent specification template
- Repository structure
- Framework adapter
- Standard prompts and instructions
- Tool/skill integration
- Unit and integration tests
- Evaluation dataset template
- Security controls
- Observability instrumentation
- IaC and deployment pipeline
- Documentation

**Suggested repository structure**
```
agent-product/
  agent.yaml
  src/
  skills/
  tools/
  prompts/
  workflows/
  tests/
  evaluations/
  policies/
  infrastructure/
  docs/
  .github/workflows/
```

**Technology choices**
* Agent framework: Strands initially; LangGraph as an approved alternative.
* Runtime: Amazon Bedrock AgentCore.
* Workflow: AWS Step Functions.
* Tool integration: AgentCore Gateway and MCP.
* Model access: Enterprise AI Gateway and Amazon Bedrock.
* Infrastructure: Terraform or AWS CDK.
* CI/CD: Existing enterprise GitHub Actions or equivalent.
* Registry: Git-based metadata initially, followed by an enterprise catalog.

These should be validated against the client's Day 1 architecture decisions.

## Part 3. Governance by Design
### 8. Engineering Gates and Evidence

Governance should be embedded in the pipeline rather than added at the end.

| Gate |	Required evidence	| Enforcement |
|------|---------------------------------------------------|----------------------------------|
| G1 | Intake	Owner, purpose, risk, acceptance criteria	| Schema validation + review |
| G2 | Reuse	Existing asset assessment |	Registry query + decision |
| G3 | Design	Architecture, threat model, NFRs	| Architecture review |
| G4 | Build	Tests, dependency scan, artifact integrity | CI pipeline |
| G5 | Evaluation	Quality, security, performance results | Automated thresholds |
| G6 | Governance	Policy results, approvals, release evidence |	Policy engine + human approval |
| G7 | Deployment	Approved artifact, deployment configuration |	CI/CD enforcement |
| G8 | Operations	Health checks, telemetry, rollback readiness |	Operational acceptance |

**Evaluation dimensions**
- Functional correctness
- Task completion
- Groundedness
- Tool-use correctness
- Unauthorized action prevention
- Prompt injection resistance
- Latency
- Token consumption
- Cost per successful task
- Regression performance

Evaluation thresholds should be defined by agent archetype and risk level.

A knowledge assistant and a production remediation agent should not have identical release requirements.

### 9. Audit, Lineage, and Traceability

The factory should establish end-to-end traceability:

Jira requirement → Agent specification → Architecture → Source commit → Tests → Evaluation → Approval → Release → Deployment → Execution

**Minimum audit evidence**
- Requirement ID
- Agent and dependency versions
- Source commit and artifact digest
- Model and prompt configuration
- Evaluation results
- Policy decision
- Human approver
- Deployment environment
- Runtime identity
- Execution trace ID
- Tool actions and outcomes

**Key principle**

Every production deployment should be reproducible and attributable to an approved release.

Generated code must not be promoted simply because a meta-agent declares it ready.

### 10. AgentOps and Health Checks

The Operations Meta-Agent should consume telemetry, but operational monitoring must not depend on an LLM being available.

**Four health dimensions**
| Dimension |	Measures |
|------------------------|--------------------------------------------------------------|
| Technical health | Availability, latency, failures, retries, CPU/memory where exposed |
| Agent execution health | Tool errors, loops, timeout, incomplete tasks |
| Quality health | Task success, correctness, groundedness, user feedback |
| Economic health	| Tokens, model cost, tool cost, cost per successful execution |

**Recommended implementation**
* AgentCore Observability
* CloudWatch
* OpenTelemetry instrumentation
* AgentCore Evaluations
* Enterprise cost dashboards
* Alerting and incident management

The Operations Agent can recommend remediation, but automated changes should follow approved change-control policies.

**Operational controls**

Every production agent should have:

- Defined owner
- SLOs
- Execution limits
- Cost budgets
- Alert thresholds
- Runbook
- Rollback mechanism
- Kill switch
- Evaluation schedule
- Retirement process

## Part 4. Transitional Agent Factory Roadmap

For a greenfield factory, following four maturity increments are recommended.

| Capability	| T1: Assisted Engineering	| T2: Standardized Factory	| T3: Automated Factory	| T4: Adaptive Factory |
|-------------|---------------------------|---------------------------|-----------------------|----------------------|
| Intake | Jira + template | Structured specification |	Automated refinement | Self-service requests |
| Architecture |	Human-led	| Pattern-driven | Architecture Agent	| Optimized recommendations |
| Reuse	| Manual discovery | Searchable catalog	| Discovery Agent	| Automated composition |
| Build	| Templates + coding assistant | Golden paths |	Builder Agent	| Multi-agent engineering |
| Evaluation | Manual + CI tests | Standard suites | Evaluation Agent | Continuous evaluation |
| Governance | Human reviews | Automated policy checks | Evidence automation | Continuous assurance |
| Deployment | Standard CI/CD |	Automated environments | Governed deployment workflow	| Progressive delivery |
| Operations | Basic monitoring	| Standard AgentOps	| Operations Agent | Continuous optimization |

**Recommended first implementation**

Build one complete vertical slice:

Jira request → Agent specification → Golden path → Generated implementation → Evaluation → Approval → AgentCore deployment → AgentOps

Use the Incident Resolution Agent or another representative, low-to-moderate-risk use case.

For the first iteration, keep remediation actions simulated or approval-gated.

- First milestone acceptance checklist
- Structured request accepted
- Agent specification generated and reviewed
- Reusable tools/skills identified
- Architecture pattern selected
- Repository generated from template
- Agent deployed to development
- Automated evaluation executed
- Governance evidence generated
- Production approval enforced
- Production deployment completed
- Runtime telemetry visible
- Rollback demonstrated

Jira and registry updated with release evidence

This proves the engineering methodology before investing in a sophisticated multi-agent factory.

## Part 5. Agent Engineering Methodology

Agree on a practical Agent Engineering Methodology and the minimum viable Agent Factory that can progressively automate the journey from business requirements to governed, production-ready agents.

| Topic	| Discussion points	| Decisions expected |
|---------------------------------------|-----------------------------------------------------------|------------------------------------|
|	Vision and end-to-end pipeline	| Inputs, outputs, lifecycle, human vs automated responsibilities |	Factory scope and canonical intake |
|	Agent metamodel and building blocks	| Agent specification, tools, skills, workflows, registry |	Minimum agent contract |
|	Architecture and execution patterns	| Golden paths, frameworks, orchestration, runtime	| Initial supported patterns |
| Factory meta-agents	| Roles, orchestration, artifacts, handoffs, failure recovery	| Initial meta-agent scope |
| Governance and AgentOps	| Evaluation gates, approvals, audit, telemetry, health	| Mandatory production controls |
| MVP and transition roadmap |	First vertical slice, dependencies, automation increments	| MVP scope and milestones |
| Decisions and actions	| Open questions, ownership, follow-ups	| Action register |

## Part 6. Key Discussion and Decision Points

Ten decision points for the successful reference implementation.

| ID | Discussion question | Recommended starting position |
|----|---------------------------------------|-----------------------------------------------------------------------------|
| D1 | What initiates agent development?	| Jira + structured agent specification |
| D2 | What is the canonical agent artifact? |	Versioned, framework-neutral agent manifest | 
| D3 | What should the factory generate?	| Code, configuration, tests, IaC, docs, governance evidence |
| D4 | How are reusable assets discovered?	| Registry-backed discovery, Git initially |
| D5 | What execution patterns are supported?	| Single agent, tool-using, workflow, event-driven first |
| D6 | What is the factory orchestration approach? |	Durable Step Functions workflow coordinating specialized agents |
| D7 | What should be autonomous?	| Requirements refinement, generation, test creation; not unrestricted production changes |
| D8 | How is quality enforced?	| Risk-based evaluation suites and deterministic gates |
| D9 | How are deployments governed?	| Existing enterprise CI/CD with explicit production approvals |
| D10	| What is the first MVP?	| One end-to-end vertical slice with reusable templates and controls |

## Part 7. Information Required from the Client
**Engineering ecosystem**
- Jira, GitHub/GitLab, CI/CD, IaC standards?
- Existing developer portals or software catalogs?
- Existing coding assistants and approved development tools?

**Architecture**
- Preferred agent frameworks?
- AgentCore implementation maturity?
- AI Gateway and AgentCore Gateway availability?
- Existing tool/MCP standards?

**Governance**
- Existing software release approvals?
- Security scanning and policy engines?
- Required evaluation evidence?
- Risk classification and audit requirements?

**Operations**
- CloudWatch, Datadog, Grafana, or other monitoring?
- Existing SRE/SLO standards?
- Incident and change management integration?
- Cost allocation model?

**Ownership**
- Who owns the factory?
- Who owns agent products?
- Who approves generated architectures?
- Who operates production agents?
- Who maintains shared skills and tools?

## Part 8. Expected Outputs

| Artifact | Expected result |
|---------------------------------|--------------------------------------------------|
| Agent Engineering Lifecycle v1	| Agreed pipeline, stages, artifacts, and gates |
| Agent Metamodel v1	| Minimum canonical specification and relationships |
| Factory Architecture v1 |	Meta-agent responsibilities, orchestration, integrations |
| Golden Path Catalog v1 | Initial supported agent and execution patterns |
| MVP Backlog & Roadmap	| Prioritized capabilities, dependencies, milestones |
| Decision & Action Register |Agreed positions, unresolved concerns, owners |


## Part 9: From Agents to Industrial Agent Factory

**Core Principle:** We are not building an agent that writes other agents. We are building an enterprise engineering system in which AI agents progressively automate requirements, architecture, development, testing, deployment preparation, and operational improvement, while enterprise standards and governance remain consistently enforced.

**1. What are we trying to industrialize?**

The complete journey from a business requirement to a production-ready agent.

**2. What makes an agent an enterprise-grade product?**

A standardized specification, reusable components, approved architecture, quality evidence, governance controls, and operational commitments.

**3. How does the Agent Factory industrialize that process?**

By using specialized meta-agents to automate engineering activities while retaining deterministic controls, durable workflow orchestration, and human accountability.

**4. How do we get there incrementally?**

Start with a governed engineering pipeline and a small number of reusable golden paths. Introduce meta-agents incrementally, proving their reliability before expanding autonomy.
