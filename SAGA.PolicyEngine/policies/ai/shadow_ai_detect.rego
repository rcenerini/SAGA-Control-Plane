package saga.infra.shadow_ai

import future.keywords.contains
import future.keywords.if
import future.keywords.in

# Whitelist de IA Corporativa
allowed_ai_gateways := [
    "corp-ai-gateway.internal.domain"
]

# Blacklist de APIs Comerciais Diretas Open/Anthropic
banned_commercial_apis := [
    "api.openai.com",
    "api.anthropic.com",
    "aistudio.google.com"
]

# Avalia Terraform Resources: (ex: aws_apigatewayv2_integration, azurerm_linux_web_app env)
deny contains msg if {
    some resource in input.resource_changes
    # Verifica se há configurações "uri" ou endpoints apotando para IAs Comerciais sem passar pelo Gateway
    has_banned_endpoints(resource.change.after)
    msg := sprintf("[SAGA-A03] TERRAFORM SHADOW AI DETECTED: O recurso '%s' tenta se comunicar via DNS com '%s'. O Paved Road exige que toda chamada de LLM passe pelo 'Corporate AI Gateway' (Option B & C).", [resource.name, find_banned_endpoint(resource.change.after)])
}

has_banned_endpoints(state) if {
    some key, val in state
    is_string(val)
    some banned in banned_commercial_apis
    contains(val, banned)
}

find_banned_endpoint(state) = endpoint if {
    some key, val in state
    is_string(val)
    some banned in banned_commercial_apis
    contains(val, banned)
    endpoint := banned
}
