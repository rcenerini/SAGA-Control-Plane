package saga.ai.enforcement

import future.keywords.contains
import future.keywords.if
import future.keywords.in

# Lista de bibliotecas ou dependências conhecidas de IA
ai_packages := [
    "langchain",
    "openai",
    "anthropic",
    "semantic-kernel",
    "huggingface-hub",
    "llama-index"
]

# Avalia se existe o arquivo ".ai-bom.json" no escopo do confest test
ai_bom_exists if {
    input.ai_bom != null
}

# Falha ativada se uma dependencia sensível estiver presente num package.json/requirements.txt MAS não tiver AI-BOM
deny contains msg if {
    not ai_bom_exists
    some pkg in ai_packages
    # Mockando que a entrada detectou um package de IA
    pkg_in_dependencies(pkg)
    msg := sprintf("[SAGA-A01] SHADOW AI DETECTED: O projeto consome biblioteca de IA restrita ('%s') sem a obrigatoriedade do '.ai-bom.json' na raiz do repositorio.", [pkg])
}

# Regra: Autonomous Level High Exige Red Team Approval
deny contains msg if {
    ai_bom_exists
    input.ai_bom.agentAutonomyLevel == "FullyAutonomous"
    msg := "[SAGA-A02] GUARDRAIL: Agentes 'FullyAutonomous' exigem override via 'Emergency Risk Exception Workflow' aprovado pelo Superintendente antes do Deploy."
}

# Aux checker
pkg_in_dependencies(pkg) if {
    input.dependencies[_] == pkg
}
