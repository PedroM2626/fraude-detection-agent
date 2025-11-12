import pytest
from fastapi.testclient import TestClient
from main import app
from unittest.mock import patch, MagicMock

client = TestClient(app)

def test_analisar_ameacas_success():
    with patch('main.client') as mock_openai_client:
        mock_openai_client.chat.completions.create.return_value = MagicMock()
        mock_openai_client.chat.completions.create.return_value.to_dict.return_value = {
            "threat_model": [
                {
                    "Threat Type": "Spoofing",
                    "Scenario": "Cenário de teste",
                    "Potential Impact": "Impacto de teste"
                }
            ],
            "improvement_suggestions": [
                "Sugestão de melhoria de teste"
            ]
        }

        response = client.post(
            "/analisar_ameacas",
            files={"imagem": ("test_image.png", b"fake_image_content", "image/png")},
            data={
                "tipo_aplicacao": "Web",
                "autenticacao": "OAuth",
                "acesso_internet": "Sim",
                "dados_sensiveis": "Sim",
                "descricao_aplicacao": "Uma aplicação de teste"
            }
        )
        assert response.status_code == 200
        assert "threat_model" in response.json()["content"]
        assert "improvement_suggestions" in response.json()["content"]

def test_analisar_ameacas_invalid_input():
    response = client.post(
        "/analisar_ameacas",
        files={"imagem": ("test_image.png", b"fake_image_content", "image/png")},
        data={
            "tipo_aplicacao": "Web",
            "autenticacao": "OAuth",
            "acesso_internet": "Sim",
            "dados_sensiveis": "Sim",
            # "descricao_aplicacao": "Faltando descrição"
        }
    )
    assert response.status_code == 422 # Unprocessable Entity (FastAPI validation error)

def test_analisar_ameacas_openai_error():
    with patch('main.client') as mock_openai_client:
        mock_openai_client.chat.completions.create.side_effect = Exception("Erro simulado do OpenAI")

        response = client.post(
            "/analisar_ameacas",
            files={"imagem": ("test_image.png", b"fake_image_content", "image/png")},
            data={
                "tipo_aplicacao": "Web",
                "autenticacao": "OAuth",
                "acesso_internet": "Sim",
                "dados_sensiveis": "Sim",
                "descricao_aplicacao": "Uma aplicação de teste"
            }
        )
        assert response.status_code == 500
        assert "error" in response.json()
        assert "Erro simulado do OpenAI" in response.json()["error"]