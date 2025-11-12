import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
from main import app

client = TestClient(app)

@pytest.fixture
def mock_openai_client():
    with patch("main.client") as mock_client:
        yield mock_client

def test_analisar_ameacas_integration_success(mock_openai_client):
    # Mock da resposta da API OpenAI
    mock_openai_client.chat.completions.create.return_value = MagicMock(
        to_dict=lambda: {
            "threat_model": [
                {"Threat Type": "Spoofing", "Scenario": "Cenário de teste", "Potential Impact": "Impacto de teste"}
            ],
            "improvement_suggestions": ["Sugestão de teste"]
        }
    )

    # Dados de exemplo para a requisição
    image_content = b"fake_image_content"
    files = {"imagem": ("test_image.png", image_content, "image/png")}
    data = {
        "tipo_aplicacao": "Web",
        "autenticacao": "OAuth",
        "acesso_internet": "Sim",
        "dados_sensiveis": "Sim",
        "descricao_aplicacao": "Uma aplicação web de teste."
    }

    response = client.post("/analisar_ameacas", files=files, data=data)

    assert response.status_code == 200
    assert "threat_model" in response.json()
    assert "improvement_suggestions" in response.json()
    mock_openai_client.chat.completions.create.assert_called_once()

def test_analisar_ameacas_integration_openai_error(mock_openai_client):
    # Simula um erro da API OpenAI
    from openai import OpenAIError
    mock_openai_client.chat.completions.create.side_effect = OpenAIError("Erro simulado da OpenAI")

    image_content = b"fake_image_content"
    files = {"imagem": ("test_image.png", image_content, "image/png")}
    data = {
        "tipo_aplicacao": "Web",
        "autenticacao": "OAuth",
        "acesso_internet": "Sim",
        "dados_sensiveis": "Sim",
        "descricao_aplicacao": "Uma aplicação web de teste."
    }

    response = client.post("/analisar_ameacas", files=files, data=data)

    assert response.status_code == 500
    assert "error" in response.json()
    assert "Erro na comunicação com a API OpenAI" in response.json()["error"]
    mock_openai_client.chat.completions.create.assert_called_once()

def test_analisar_ameacas_integration_invalid_input():
    # Teste com entrada inválida (campo faltando)
    image_content = b"fake_image_content"
    files = {"imagem": ("test_image.png", image_content, "image/png")}
    data = {
        "tipo_aplicacao": "Web",
        "autenticacao": "OAuth",
        "acesso_internet": "Sim",
        "dados_sensiveis": "Sim",
        # "descricao_aplicacao": "Uma aplicação web de teste." # Campo faltando
    }

    response = client.post("/analisar_ameacas", files=files, data=data)

    assert response.status_code == 422 # FastAPI retorna 422 para erros de validação
    assert "detail" in response.json()