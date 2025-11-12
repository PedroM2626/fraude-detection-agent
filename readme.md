# Detecção de Fraudes com Agentes de IA

Olá! Este projeto é uma solução que desenvolvi para detecção de fraudes utilizando agentes de IA. Ele combina um backend em FastAPI (Python) com um frontend em HTML/CSS/JS para visualização interativa.

## Funcionalidades

*   **Análise de Arquitetura**: Faça upload de imagens da arquitetura do sistema e preencha informações relevantes.
*   **Geração de Modelo de Ameaças**: Utiliza Azure OpenAI para gerar automaticamente um modelo de ameaças baseado na metodologia STRIDE.
*   **Visualização Interativa**: O modelo de ameaças é exibido em um grafo interativo, construído com Cytoscape.js.
*   **Sugestões de Melhoria**: Receba sugestões para aprimorar o modelo de ameaças.
*   **Exportação**: Opção para imprimir ou exportar o grafo gerado.

## Como Rodar o Projeto

### 1. Pré-requisitos

Certifique-se de ter o seguinte instalado:

*   **Python 3.10+**
*   **Node.js** (opcional, para servir o frontend localmente)
*   **Conta e Deployment no Azure OpenAI**: Você precisará configurar um serviço de OpenAI no Azure.

### 2. Clonando o Repositório

```bash
git clone https://github.com/PedroM2626/fraude-detection-agent.git
cd fraude-detection-agent
```

### 3. Configuração do Backend (FastAPI)

1.  **Navegue até a pasta do backend**:
    ```bash
    cd .
    ```
2.  **Crie e ative um ambiente virtual** (recomendado):
    ```bash
    python -m venv .venv
    .venv\Scripts\activate   # No Windows
    source .venv/bin/activate  # No Linux/macOS
    ```
3.  **Instale as dependências**:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Variáveis de Ambiente**: Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis. Você pode usar o `.env.example` como base.

    ```env
    OPENAI_API_TYPE=azure # Use 'azure' para Azure OpenAI ou 'openai' para OpenAI padrão

    # Se OPENAI_API_TYPE=azure
    AZURE_OPENAI_API_KEY=sua_chave_api_aqui
    AZURE_OPENAI_ENDPOINT=https://seu-endpoint.openai.azure.com/
    AZURE_OPENAI_API_VERSION=2023-05-15
    AZURE_OPENAI_DEPLOYMENT_NAME=nome-do-seu-deployment

    # Se OPENAI_API_TYPE=openai
    OPENAI_API_KEY=sua_chave_api_aqui
    OPENAI_BASE_URL=https://api.openai.com/v1 # Opcional, se usar um endpoint customizado
    ```
5.  **Execute o backend**:
    ```bash
    uvicorn main:app --reload --host 0.0.0.0 --port 8001
    ```
    O backend estará disponível em `http://localhost:8001`.

### Documentação da API

Com o servidor backend rodando, você pode acessar a documentação interativa da API nos seguintes endpoints:

*   **Swagger UI:** `http://localhost:8001/docs`
*   **ReDoc:** `http://localhost:8001/redoc`

### 4. Configuração do Frontend

1.  O frontend está no arquivo `index.html` na raiz do projeto.
2.  Basta abrir o arquivo `index.html` diretamente no seu navegador.
3.  O frontend espera que o backend esteja rodando em `http://localhost:8001`.

### 5. Tratamento de Erros

O backend agora inclui um tratamento de erros aprimorado e logging detalhado para facilitar a depuração e monitoramento. Erros específicos da API OpenAI e erros de validação de entrada são tratados separadamente, e erros internos do servidor são registrados com informações adicionais.

### 6. Testes

*   **Testes Unitários**: Os testes unitários para o backend (FastAPI) foram implementados usando `pytest`. Para executá-los, navegue até a raiz do projeto e execute:

    ```bash
    pytest tests/test_main.py
    ```

*   **Testes de Integração**: Os testes de integração para o backend (FastAPI) foram implementados usando `pytest` e `httpx`. Para executá-los, navegue até a raiz do projeto e execute:

    ```bash
    pytest tests/test_integration.py
    ```

*   **Testes de Aceitação**: Os testes de aceitação para o backend (FastAPI) foram implementados usando `pytest` e `httpx`. Para executá-los, navegue até a raiz do projeto e execute:

    ```bash
    pytest tests/test_acceptance.py
    ```

## Containerização com Docker

Para facilitar a implantação e o ambiente de desenvolvimento, o projeto inclui um `Dockerfile`.

**Nota**: Não é necessário montar a imagem Docker neste momento, conforme solicitado.

### Como usar o Dockerfile (sem montar a imagem):

1.  Certifique-se de ter o Docker instalado em sua máquina.
2.  Navegue até a raiz do projeto onde o `Dockerfile` está localizado.
3.  O `Dockerfile` define o ambiente necessário para a aplicação, incluindo as dependências Python.

O `Dockerfile` realiza as seguintes etapas:

*   Usa a imagem base `python:3.9-slim-buster`.
*   Define o diretório de trabalho `/app`.
*   Copia o arquivo `requirements.txt` e instala as dependências.
*   Copia o restante do código da aplicação para o contêiner.
*   Expõe a porta `8000`.
*   Define o comando para iniciar a aplicação usando `uvicorn`.

Para construir a imagem (se você tiver espaço disponível no futuro):

```bash
docker build -t fraude-detection-api .
```

Para executar o contêiner (se a imagem estiver construída):

```bash
docker run -p 8000:8000 fraude-detection-api
```



```
fraude-detection-agent/
│
├── .env                 # Variáveis de ambiente (não versionado)
├── .env.example         # Exemplo de variáveis de ambiente
├── .gitignore           # Arquivos e diretórios a serem ignorados pelo Git
├── index.html           # Frontend da aplicação
├── main.py              # Backend da aplicação (FastAPI)
├── readme.md            # Este arquivo
└── requirements.txt     # Dependências do Python
```

## Dúvidas?

Se tiver alguma dúvida ou precisar de ajuda, sinta-se à vontade para entrar em contato!