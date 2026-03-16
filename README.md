# SAGA Control Plane

<div align="center">
  <h3>Security Architecture Guardian & Analyzer</h3>
  <p><em>O Mais Avançado Ecossistema Corporativo de IA-SecDevOps e Dados em Zero Trust</em></p>
</div>

---

## 📋 Visão Geral

O **SAGA Control Plane** é um framework avançado de arquitetura corporativa desenhado para transformar a segurança, de um antigo gargalo "*gatekeeper*", em uma **Paved Road** (Estrada Pavimentada) invisível e self-service.

Ao se integrar nativamente aos modernos pipelines de CI/CD, o SAGA impõe padrões de "Security by Default" e "Security by Design". Além disso, ele é pioneiro na fronteira do **AI-SecDevOps**, estabelecendo uma governança robusta sobre Agentes de IA Autônomos, detectando o uso de "Shadow AI" e impondo controles criptográficos em tempo de execução para compliance PCI-DSS (direto da caixa).

*Read this documentation in [English](README.en.md).*

---

## 🛡️ Pilares Centrais (A Triforce da Arquitetura)

A fundação do SAGA opera no coração do ciclo de vida de Integração e Entrega Contínuas (CI/CD) através de três pilares interdependentes:

### 1. Paved Road: Workflows de Deploy "Golden"
- **OIDC Secretless Deploy:** Deploys em nuvem (AWS/Azure/GCP) são autenticados via tokens JWT (OpenID Connect). Isso elimina a necessidade de credenciais estáticas ou tokens de longa duração nos repositórios, garantindo deployments em padrão *Zero Trust*.
- **Integridade da Cadeia de Suprimentos (Cosign):** Todo artefato compilado ou imagem de contêiner é assinado digitalmente usando ferramentas *Keyless* (Sigstore/Cosign). A procedência (Provenance) e os SBOMs são verificados antes do deploy, blindando a organização contra "envenenamentos" na cadeia de desenvolvimento (Supply Chain Security).

### 2. Guardiões Declarativos: Policy-as-Code (OPA)
- **Open Policy Agent (OPA) / Rego:** Uma engine de inspeção passiva que avalia a Infraestrutura como Código (Terraform, manifestos Kubernetes) ainda nos *Pull Requests*.
- **Obrigatoriedade do AI-BOM:** Projetos que alavancam Inteligência Artificial são estritamente obrigados a declarar o AI-BOM (*AI Bill of Materials*), detalhando Modelos, Papéis e Ferramentas (MCP - Model Context Protocol).
- **Bloqueio de Shadow AI:** Módulos e políticas Rego verificam dependências obscuras nos códigos. Se uso proibido de APIs Generativas (*ex: chamadas diretas HTTP à OpenAI/Anthropic não-proxeadas*) for detectado sem um AI-BOM válido, a pipeline quebra preventivamente.

### 3. O Oráculo: Modelagem de Ameaça por Agentes
- **Threat Modeling Contínuo:** O SAGA usa uma pipeline de IA customizada que analisa alterações arquiteturais mapeando o `git diff` de cada PR.
- **Enforcement Lógico & OWASP LLM 10:** O Oráculo cruza as alterações contra o modelo *OWASP LLM Top 10*, identificando vulnerabilidades lógicas complexas, como *Indirect Prompt Injection* ou privilégios autônomos inseguros, bloqueando o código *antes* de tentar fazer o merge.
- **Adversarial Fuzzing Ativo:** Jobs automatizados de pentest injetam payloads de *Jailbreak* e exfiltração de PII nos endpoints de IA recém-instanciados em QA para testar a resistência dos *Guardrails* da aplicação.

---

## 🚀 Fase 2: Runtime & Data Security Control Plane

Elevando do Pipeline para os Ambientes de Produção, o SAGA introduz soluções pesadas para integração e resiliência de dados em tempo de execução:

- **PCI Tokenization Data Bus:** Um Barramento de Dados via SDK ou Sidecar que intercepta requisições internas, substituindo invisivelmente informações sensíveis de identificação (PII) ou Números de Cartões (PAN) por Tokens (*Format-Preserving Encryption - FPE*) anted de salvar no banco de dados. Isso remove o peso excruciante do escopo de auditoria do PCI-DSS sobre as *squads*.
- **Hybrid Zero Trust Mesh:** Exige criptografia ponto-a-ponto para tráfego entre microsserviços Cloud e *On-Premises* legado. Sidecars da malha (Envoy/Linkerd) impõem o controle rigorosíssimo (mTLS) utilizando as identidades verificadas via provedor de certificado SPIFFE/Spire.
- **API Sentinel:** Ferramenta *Fuzzer* agressiva contra arquivos BOLA/Swagger internos visando atestar vulnerabilidade estrutural de Autorização (BOLA) antes do lançamento do Mulesoft API Gateway para roteamento edge corporativo.
- **Data Quality & ML Poisoning Check:** Sensores que atuam direto em Data Lakes (ex: Databricks) para validarem *PII Tags* e garantirem a estrita prevenção da ingestão de dados tóxicos/venenosos nos dutos de retreinamento dos Large Language Models produtivos.

---

## 🏗️ Estrutura do Repositório

Organizado nos módulos corporativos:

```plaintext
SAGA-Control-Plane/
├── .github/workflows/          # O Template YAML Paved Road do Pipeline
├── SAGA.PolicyEngine/          # Gatekeeper com Scripts Rego (OPA)
│   ├── policies/ai/            # Detecção de Shadow AI & Missing AI-BOM
│   └── ai-bom.schema.json      # O modelo JSON obrigatório para governança do AI-BOM
├── SAGA.AgenticReviewer/       # O Oráculo LLM
│   ├── src/analyzer/           # Scripts Python lendo Pull Request diffs e injetados na IA
│   └── src/tests/              # Fuzzers (Pen-Test) simulando Jailbreaks
└── SAGA.DataSecBus/            # Runtime Data Security & Cripto Tokenization Runtime
    └── sdk/                    # Decoradores FPE / Vault Abstractions
```

---

## 🛠️ Início Rápido (Quick Start)

**Uso pretendido às Squads (Desenvolvedores):**

A grande vantagem arquitetural é a abstação da complexidade. Para que as equipes ganhem a Proteção Automática (Threat Model, Signature e Deploy OIDC), basta invocar a "Paved Road" (Estrada Ouro) em seu `.github/workflows/deploy.yml`:

```yaml
name: Deploy Application
on:
  push:
    branches:
      - main

jobs:
  deploy:
    uses: minha-empresa/SAGA-Control-Plane/.github/workflows/golden-deploy-aws.yml@v1
    with:
      image_name: "meu-microsservico-pagamentos"
      aws_region: "us-east-1"
```

*Pronto! Todo o rigor de Assinaturas Cosign e bloqueios OPA estarão atuando nos bastidores sem frustração manual.*

---

## 🛑 Fluxo Emergencial de Risco (Quebra de Vidro)

No mundo de negócios pesados, eventuais interrupções técnicas precisam de válvula de escape. O SAGA engloba o botão `Emergency Risk Verification`:
Se o Agentic Reviewer trancar uma esteira crítica no dia da promoção do código, a Squad aciona a revisão gerencial. O repositório irá transitar para aprovação humana e exigir o "Aprove" direto e formal do **Superintendente/Executivo** apontado nos GitHub Environment Checks, catalogando a bypass executada no registro central de *Dívida Técnica de Segurança* (*Risk Accepted*).

---

> **Nota:** Este Control Plane (SAGA) não fornece chaves privadas ou ambientes literais. Implementações exigem amarração de *IdPs OIDC* e cofres de Hardware (*HSM Vaults*) reais conectados no DataSecBus.

<div align="center">
  <small><em>Construído para a Resiliência e Confiança Corporativa Total. 2026.</em></small>
</div>
