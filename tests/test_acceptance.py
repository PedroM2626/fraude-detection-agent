import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_acceptance_analisar_ameacas_success():
    """Testa o cenário de aceitação de análise de ameaças com sucesso."""
    response = client.post(
        "/analisar_ameacas",
        json={
            "transacao_id": "12345",
            "dados_transacao": {
                "valor": 100.00,
                "moeda": "BRL",
                "descricao": "Compra online",
                "metodo_pagamento": "cartao_credito",
                "status": "aprovada"
            },
            "historico_comportamental": {
                "compras_recorrentes": True,
                "valor_medio_compras": 50.00,
                "frequencia_compras": "semanal"
            },
            "informacoes_contextuais": {
                "localizacao": "Sao Paulo",
                "horario": "2023-10-27T10:00:00Z",
                "dispositivo": "mobile"
            }
        }
    )
    assert response.status_code == 200
    assert "analise_fraude" in response.json()
    assert "nivel_risco" in response.json()["analise_fraude"]
    assert "recomendacoes" in response.json()["analise_fraude"]

def test_acceptance_analisar_ameacas_invalid_input():
    """Testa o cenário de aceitação com entrada inválida."""
    response = client.post(
        "/analisar_ameacas",
        json={
            "transacao_id": "12345",
            "dados_transacao": {
                "valor": "abc",  # Valor inválido
                "moeda": "BRL",
                "descricao": "Compra online",
                "metodo_pagamento": "cartao_credito",
                "status": "aprovada"
            },
            "historico_comportamental": {
                "compras_recorrentes": True,
                "valor_medio_compras": 50.00,
                "frequencia_compras": "semanal"
            },
            "informacoes_contextuais": {
                "localizacao": "Sao Paulo",
                "horario": "2023-10-27T10:00:00Z",
                "dispositivo": "mobile"
            }
        }
    )
    assert response.status_code == 422  # Unprocessable Entity
    assert "detail" in response.json()

def test_acceptance_api_docs_accessible():
    """Testa se a documentação da API (Swagger UI) está acessível."""
    response = client.get("/docs")
    assert response.status_code == 200
    assert "Swagger UI" in response.text

def test_acceptance_api_redoc_accessible():
    """Testa se a documentação da API (ReDoc) está acessível."""
    response = client.get("/redoc")
    assert response.status_code == 200
    assert "ReDoc" in response.text