# Detecção de Fraudes com Agentes de IA

Olá! Este projeto é uma solução para detecção de fraudes utilizando agentes de IA. Ele combina um backend em FastAPI (Python) com um frontend em HTML/CSS/JS para visualização interativa.

## Funcionalidades

*   **Análise de Arquitetura**: Faça upload de imagens da arquitetura do sistema e preencha informações relevantes.
*   **Geração de Modelo de Ameaças**: Utiliza Azure OpenAI ou a API padrão do OpenAI para gerar automaticamente um modelo de ameaças baseado na metodologia STRIDE.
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

*   Usa a imagem base `python:3.12-slim-bookworm`.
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



## Implementação de CI/CD (Integração Contínua/Entrega Contínua)

A implementação de CI/CD é crucial para automatizar o processo de desenvolvimento, teste e implantação da aplicação, garantindo entregas mais rápidas e confiáveis.

### Considerações para CI/CD:

1.  **Integração Contínua (CI)**:
    *   **Gatilhos**: Configurar pipelines para serem acionados automaticamente em cada push ou pull request para o repositório principal.
    *   **Testes Automatizados**: Executar automaticamente os testes unitários, de integração e de aceitação para garantir que novas alterações não introduzam regressões.
    *   **Análise de Código Estática**: Integrar ferramentas como `flake8`, `pylint` ou `SonarQube` para manter a qualidade do código e identificar possíveis vulnerabilidades.
    *   **Construção da Imagem Docker**: Se a containerização for utilizada, o pipeline de CI deve construir e versionar a imagem Docker da aplicação.

2.  **Entrega Contínua (CD)**:
    *   **Implantação Automatizada**: Após a aprovação de todas as etapas de CI, o pipeline de CD deve ser capaz de implantar automaticamente a aplicação em um ambiente de staging ou produção.
    *   **Estratégias de Implantação**: Considerar estratégias como Blue/Green Deployment ou Canary Releases para minimizar o tempo de inatividade e o risco durante as implantações.
    *   **Monitoramento e Rollback**: Integrar ferramentas de monitoramento para observar o desempenho da aplicação após a implantação e ter a capacidade de realizar rollbacks rápidos em caso de problemas.

### Ferramentas Potenciais:

*   **GitHub Actions**: Para projetos hospedados no GitHub, oferece uma solução de CI/CD integrada e flexível.
*   **GitLab CI/CD**: Para projetos hospedados no GitLab, com funcionalidades robustas de CI/CD.
*   **Jenkins**: Uma ferramenta de automação de código aberto amplamente utilizada, que pode ser hospedada em sua própria infraestrutura.
*   **Azure DevOps Pipelines**: Para projetos que utilizam o ecossistema Azure, oferece integração profunda com outros serviços Azure.

### Próximos Passos:

*   Escolher uma ferramenta de CI/CD adequada com base na infraestrutura e nas preferências da equipe.
*   Definir os estágios do pipeline (build, test, deploy).
*   Configurar o pipeline para automatizar as etapas de CI/CD.

## Otimizações de Performance

A performance da aplicação é fundamental para garantir uma boa experiência do usuário e a eficiência dos recursos. Abaixo estão algumas áreas e estratégias para otimização de performance:

### 1. Cache

O cache pode reduzir significativamente a latência e a carga do servidor, armazenando resultados de operações caras ou frequentemente acessadas.

*   **Cache de Respostas da API**: Para endpoints que retornam dados que não mudam com frequência, pode-se implementar cache no nível da API. Ferramentas como `FastAPI-Cache` ou `Redis` podem ser utilizadas.
*   **Cache de Dados do OpenAI**: Se as chamadas para a API do OpenAI forem repetitivas para as mesmas entradas, considerar o cache dessas respostas para evitar chamadas desnecessárias e reduzir custos.
*   **Cache no Frontend**: Implementar cache no lado do cliente (navegador) para recursos estáticos (JavaScript, CSS, imagens) e dados da API.

### 2. Otimização de Imagens (se aplicável)

Embora este projeto atual não lide diretamente com imagens, em aplicações web, a otimização de imagens é crucial.

*   **Compressão**: Comprimir imagens para reduzir o tamanho do arquivo sem perda significativa de qualidade.
*   **Formatos Modernos**: Utilizar formatos de imagem modernos como WebP ou AVIF, que oferecem melhor compressão.
*   **Carregamento Preguiçoso (Lazy Loading)**: Carregar imagens apenas quando elas estão prestes a entrar na viewport do usuário.
*   **Redimensionamento Responsivo**: Servir imagens em diferentes tamanhos para diferentes dispositivos e resoluções de tela.

### 3. Otimizações de Código e Banco de Dados (se aplicável)

*   **Consultas Eficientes**: Otimizar consultas a bancos de dados para garantir que sejam rápidas e utilizem índices adequados.
*   **Assincronicidade**: Utilizar programação assíncrona (já presente no FastAPI) para lidar com operações de I/O de forma não bloqueante.
*   **Minificação de Ativos**: Minificar arquivos JavaScript, CSS e HTML para reduzir o tamanho e o tempo de carregamento.

### Próximos Passos:

*   Identificar os gargalos de performance atuais da aplicação através de profiling e monitoramento.
*   Priorizar as otimizações com base no impacto e esforço.
*   Implementar e testar as otimizações de forma iterativa.

## Estrutura do Projeto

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

## Guia de Contribuição

Fico feliz que você queira contribuir com este projeto! Para garantir um processo de colaboração tranquilo e eficaz, por favor, siga estas diretrizes:

### 1. Fork do Repositório

*   Faça um fork do repositório para sua conta do GitHub.

### 2. Clone o Repositório Forked

*   Clone o seu fork para sua máquina local:
    ```bash
    git clone https://github.com/SeuUsuario/fraude-detection-agent.git
    cd fraude-detection-agent
    ```

### 3. Crie uma Nova Branch

*   Crie uma branch para sua feature ou correção de bug. Use nomes descritivos, como `feature/nova-funcionalidade` ou `bugfix/correcao-erro-x`.
    ```bash
    git checkout -b feature/sua-feature
    ```

### 4. Faça Suas Alterações

*   Implemente suas alterações, seguindo as boas práticas de código e o estilo existente no projeto.
*   Certifique-se de que todos os testes existentes continuem passando e adicione novos testes para suas alterações, se aplicável.

### 5. Teste Suas Alterações

*   Execute os testes unitários, de integração e de aceitação para garantir que suas alterações não introduziram regressões:
    ```bash
    pytest tests/test_main.py
    pytest tests/test_integration.py
    pytest tests/test_acceptance.py
    ```

### 6. Commit Suas Alterações

*   Faça commits claros e concisos. Use mensagens de commit que descrevam o que foi alterado e por que.
    ```bash
    git commit -m "feat: Adiciona nova funcionalidade X"
    ```

### 7. Push para o Seu Fork

*   Envie suas alterações para o seu repositório forked:
    ```bash
    git push origin feature/sua-feature
    ```

### 8. Abra um Pull Request (PR)

*   Abra um Pull Request do seu fork para a branch `main` do repositório original.
*   Forneça uma descrição detalhada das suas alterações, incluindo o problema que resolvem e como foram implementadas.
*   Seu PR será revisado e, se aprovado, será mesclado ao projeto principal.

## Dúvidas?

Se tiver alguma dúvida ou precisar de ajuda, sinta-se à vontade para entrar em contato!
```