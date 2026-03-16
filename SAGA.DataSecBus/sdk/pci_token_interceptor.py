import logging
import re
import hashlib

# Este é o Starter-Kit que intercepta chamadas na camada de domínio da aplicação (Antes do DB e Logging)
# Exemplo simplificado de Abstração via Decorator para interceptação do PAN (Primary Account Number)

class CorporateHSM_Vault:
    """Mockup do Core da Engenharia de Seguranca, abstraído da Squad."""
    def __init__(self):
        # Na vida real conecta via mTLS com o Spiffe ID no cofre KMS
        self.vault = {}
        
    def _apply_fpe(self, pan_clear: str) -> str:
        # Format-Preserving Encryption: Mantém os ultmos 4 dígitos e "Mascara" via math real o resto.
        if len(pan_clear) >= 4:
            hash_part = hashlib.sha256(pan_clear.encode()).hexdigest()[:6]
            return f"{pan_clear[:4]}-XXXX-XXXX-{pan_clear[-4:]}-{hash_part.upper()}"
        return hashlib.sha256(pan_clear.encode()).hexdigest()
        
    def tokenize(self, pan_clear: str) -> str:
        token = self._apply_fpe(pan_clear)
        self.vault[token] = pan_clear
        return token
        
    def detokenize(self, token: str, spiffe_id_caller: str) -> str:
        # "Option C: Zero Trust Mesh" & "Option D: Desidratação Controlada"
        # Só retorna o original se o serviço chamador tiver autorização no SPIFFE pra fazer detokenization
        if spiffe_id_caller != "spiffe://saga.internal/ns/gateway/sa/mulesoft-edge":
             raise PermissionError("Access Denied: Seu serviço não tem permissão para transitar PAN real. mTLS auth failed.")
        return self.vault.get(token, "NOT_FOUND")

_GLOBAL_VAULT = CorporateHSM_Vault()

def secure_data_bus(action="encrypt"):
    """
    SAGA Starter-Kit Decorator.
    Intercepta as funções das squads e varre o DTO procurando propriedades sensíveis PII/PCI.
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            payload = kwargs.get("payload", {})
            if isinstance(payload, dict):
                # Detecta padrão de cartão ou PII explicita
                if "credit_card" in payload:
                    clear_card = payload["credit_card"]
                    logging.info("[SAGA DATA BUS] Dado SENSITIVO detectado (PAN). Cortando da aplicação e enviando ao cofre central...")
                    
                    # A mágica do Paved Road (Option D): A aplicação processará o resto com o Token Mapeado, 
                    # reduzindo drasticamente o compliance PCI do serviço primário.
                    token = _GLOBAL_VAULT.tokenize(clear_card)
                    payload["credit_card"] = {"tokenized": True, "fpe_token": token}
                
                # Option B: Qualidade de BD/AI - Se tag PII for True
                if "ssn" in payload:
                    logging.info("[SAGA DATA BUS] PII Anonimizado antes de hitar o Databricks Pipeline.")
                    payload["ssn"] = "***-**-****"
                    
            kwargs["payload"] = payload
            return func(*args, **kwargs)
        return wrapper
    return decorator

# --- TESTANDO O START KIT ABSTRAÍDO (Developer Experience) ---

class SquadAppController:
    
    @secure_data_bus(action="encrypt")
    def save_payment_transaction(self, request_id: str, payload: dict):
        # A Squad (Desenvolvedor) ACHA que recabeu o cartão livre 
        # MAS O SAGA DECORATOR JÁ INTERCEPTOU O EVENTO.
        # Portanto, o 'db_insert' já salva um dado 'Limpo'.
        
        logging.info("--- Aplicação Business Logic START ---")
        logging.info("Salvando no DB: " + str(payload))
        return "200 OK - Salvo no Banco Local."

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    app = SquadAppController()
    
    request = {
        "user": "Alice",
        "ssn": "98124911-3",
        "amount": "25000",
        "credit_card": "4524810099991234"
    }
    
    print("\n1. SQUAD RECEBE API POST: O Dev chama o 'Save'")
    app.save_payment_transaction("REQ-001", payload=request)
    
    print("\n2. MULESOFT DESIDRATAÇÃO EXCEPÇÃO: O Mulesoft (API Gateway) precisa bater na Bandeira Visa")
    tkn = request["credit_card"]["fpe_token"]
    
    try:
        # Tenta reverter com app interno
        _GLOBAL_VAULT.detokenize(tkn, "spiffe://saga.internal/ns/apps/sa/squad-pagamentos")
    except PermissionError as e:
        print(f"BLOQUEIO (ZERO TRUST): {e}")
        
    # Reverte via Mulesoft identity correta
    clear_pan = _GLOBAL_VAULT.detokenize(tkn, "spiffe://saga.internal/ns/gateway/sa/mulesoft-edge")
    print(f"MULESOFT MESH AUTORIZADO (PAN CLARO RESGATADO): {clear_pan}")
