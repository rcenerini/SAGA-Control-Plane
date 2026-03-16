# SAGA Control Plane

<div align="center">
  <h3>Security Architecture Guardian & Analyzer</h3>
  <p><em>The Ultimate Enterprise AI-SecDevOps and Zero Trust Data Ecosystem</em></p>
</div>

---

## 📋 Overview

**SAGA Control Plane** is a state-of-the-art enterprise architecture framework designed to transform security from a traditional gatekeeping friction point into an invisible, self-service **Paved Road**. 

By natively integrating into modern CI/CD pipelines, SAGA enforces "Security by Default" and "Security by Design". Furthermore, it pioneers the **AI-SecDevOps** frontier, establishing robust governance over Autonomous AI Agents, detecting Shadow AI usage, and enforcing cryptographic runtime controls for PCI-DSS compliance out-of-the-box.

*Leia esta documentação em [Português](README.md).*

---

## 🛡️ Core Pillars (The Architecture Triforce)

SAGA's foundation operates within the Continuous Integration and Delivery (CI/CD) lifecycle through three interdependent pillars:

### 1. Paved Road: Golden Deploy Workflows
- **OIDC Secretless Deploy:** Cloud deployments are authenticated through OpenID Connect (OIDC) JWT tokens. This eliminates the need for long-lived, static credentials in repositories, guaranteeing Zero Trust deployments.
- **Supply Chain Integrity (Cosign):** Every built artifact and container image is digitally signed using Keyless Sigstore/Cosign. Provenance and SBOMs are verified before deployment, securing the organization against supply chain poisoning.

### 2. Declarative Guardrails: Policy-as-Code (OPA)
- **Open Policy Agent (OPA) / Rego:** A passive inspection engine evaluating Infrastructure-as-Code (Terraform, Kubernetes manifests) directly within Pull Requests.
- **AI-BOM (AI Bill of Materials) Enforcement:** Projects leveraging Artificial Intelligence are strictly required to declare an AI-BOM manifest detailing Models, Roles, and Model Context Protocol (MCP) Tools.
- **Shadow AI Blocking:** Rego policies scan application dependencies. If forbidden external Generative API usage is detected (e.g., direct unproxied calls to OpenAI) without a registered AI-BOM, the deployment pipeline is halted.

### 3. The Oracle: Agentic Threat Modeler
- **Continuous Threat Modeling:** SAGA features a customized AI pipeline that analyzes architectural changes based on PR `git diff` outputs.
- **Logical Security Enforcement:** Mapped against the OWASP LLM Top 10, the Oracle identifies vulnerabilities like *Indirect Prompt Injection* or unsafe autonomous privileges before the code merges into the mainline branch.
- **Adversarial Fuzzing:** Automated penetration testing jobs deploy Jailbreak payloads against the newly instantiated QA AI endpoints to assess Application Guardrail resilience.

---

## 🚀 Phase 2: Runtime & Data Security Control Plane

Extending beyond the Pipeline, SAGA introduces robust run-time data and integration security measures:

- **PCI Tokenization Data Bus:** An advanced Data Bus (SDK/Sidecar) that intercepts internal payloads, seamlessly replacing PII and Primary Account Numbers (PAN) with Format-Preserving Encryption (FPE) Tokens before database persistence. Reduces PCI-DSS audit scope efficiently.
- **Hybrid Zero Trust Mesh:** Mandates strict service-to-service communication restrictions traversing On-Premises and Cloud workloads. Envoy/Linkerd sidecars enforce mTLS verified via SPIFFE IDs.
- **API Sentinel:** Active Fuzzing workflows leveraging OpenAPI/RAML specifications against internal Service Meshes to prevent BOLA (Broken Object Level Authorization) and enforce mandatory edge policies.
- **Data Quality & ML Poisoning Check:** Scanners operating within Data Lakes (e.g., Databricks) validating that ML Pipeline ingestion zones are sterile against Training Data Poisoning.

---

## 🏗️ Repository Structure

SAGA Control Plane is organized into targeted sub-modules:

```plaintext
SAGA-Control-Plane/
├── .github/workflows/          # Centralized Paved Road Golden Templates
├── SAGA.PolicyEngine/          # OPA Gatekeeper containing Rego Rules
│   ├── policies/ai/            # Shadow AI & AI-BOM blocking rules
│   └── ai-bom.schema.json      # Organizational AI Bill of Material schema
├── SAGA.AgenticReviewer/       # LLM Oracles & Automated Testing Scripts
│   ├── src/analyzer/           # Diff Analyzer & Threat Modeling scripts
│   └── src/tests/              # Adversarial Red Team Fuzzers
└── SAGA.DataSecBus/            # Runtime Security & Tokenization
    └── sdk/                    # Interceptors, Decorators and FPE Tokenizers
```

---

## 🛠️ Quick Start

**Usage for Development Teams:**

To consume the SAGA environment, squads do not need to rewrite complex deployment logic. Teams opt into the *Paved Road* by referencing the Golden Pipeline in their local GitHub Actions:

```yaml
name: Deploy Application
on:
  push:
    branches:
      - main

jobs:
  deploy:
    uses: my-org/SAGA-Control-Plane/.github/workflows/golden-deploy-aws.yml@v1
    with:
      image_name: "my-squad-service"
      aws_region: "us-east-1"
```

*By referencing the template, OPA Guardrails, Threat Models, and Cosign Signatures are executed asynchronously, preserving Developer Experience (DX) while achieving elite security maturity.*

---

## 🛑 Emergency Risk Exception Workflow

In Enterprise Environments, business continuity may occasionally demand risk acceptance. SAGA incorporates a "Break-Glass" mechanism:
If the pipeline halts a critical delivery due to severe policy blocks, the developers can invoke the **Emergency Risk Verification**. The block shifts to a manual approval state, requiring mandatory sign-off from the Area Superintendent via an approved GitHub Environment Review, cataloging the bypass as Security Technical Debt.

---

> **Note:** The SAGA Control Plane is designed as an organizational asset. To ensure compliance, bypasses must be registered and cryptographic endpoints are intentionally abstracted.

<div align="center">
  <small><em>Built for Enterprise Security Resilience. 2026.</em></small>
</div>
