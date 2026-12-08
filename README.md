# VOXES AI IMAGING

Plataforma independente para ingestão de exames médicos, processamento DICOM, orquestração de modelos de IA e geração de resultados estruturados para revisão por profissionais habilitados.

> **Estado do projeto:** fundação inicial de desenvolvimento local. Esta versão não realiza diagnóstico, não gera laudo clínico validado e não deve ser utilizada para decisões assistenciais.

## Objetivos

- Ser independente de qualquer PACS específico.
- Receber estudos por conectores (inicialmente Orthanc/DICOMweb).
- Manter uma API estável para integração com PACS de terceiros.
- Orquestrar modelos externos e locais por adaptadores.
- Registrar versões de modelos, solicitações, resultados e auditoria.
- Permitir expansão progressiva para RX, TC, RM, US e outras modalidades.

## Arquitetura inicial

```text
PACS / Orthanc / outros sistemas
              |
       DICOM Gateway
              |
       Study Processor
              |
        VOXES API
              |
         AI Router
       /     |      \
   Gemini  OpenAI  Modelos locais
              |
    Resultado estruturado
              |
       Revisão profissional
```

## Stack inicial

- Python 3.12
- FastAPI + Pydantic
- PostgreSQL
- Redis (reservado para processamento assíncrono)
- Orthanc (ambiente DICOM local)
- Docker Compose
- pydicom (integração DICOM inicial)
- Adaptadores de IA adicionados na próxima etapa

## Requisitos

- Windows 10/11
- Python 3.12
- Git
- Docker Desktop com WSL2
- VS Code

## Começar localmente

1. Copie `.env.example` para `.env`.
2. Ajuste as credenciais locais. Não use credenciais de produção.
3. Crie e ative o ambiente virtual:

### PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

4. Suba os serviços de apoio:

```powershell
docker compose up -d
```

5. Inicie a API:

```powershell
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

6. Acesse:
- API: http://127.0.0.1:8000
- Swagger: http://127.0.0.1:8000/docs
- Orthanc Explorer: http://127.0.0.1:8042

## Estrutura

```text
app/
  api/v1/          Rotas HTTP versionadas
  core/            Configuração, segurança e logging
  dicom/           Conectores e processamento DICOM
  ai/              Contratos e roteamento de modelos
  database/        Persistência e sessões
  schemas/         Contratos de entrada e saída
  services/        Regras de negócio
  main.py          Inicialização FastAPI
docker/
  orthanc/         Configuração do Orthanc local
docs/
  ARCHITECTURE.md  Decisões arquiteturais
  ROADMAP.md       Etapas de implementação
tests/             Testes automatizados
```

## API inicial

- `GET /health` — saúde básica da aplicação.
- `GET /api/v1/system/info` — identificação e versão do serviço.

As rotas de envio de exames e análise por IA serão implementadas nas próximas etapas, após definir o contrato DICOM e o fluxo de segurança.

## Segurança e dados

- Nunca commitar `.env`, chaves de API, senhas ou dados de pacientes.
- Usar somente dados sintéticos ou bases públicas com licença e condições de uso verificadas durante os testes iniciais.
- Dados clínicos reais exigem autorização, base legal, controles de acesso, proteção, retenção definida e avaliação de privacidade.
- Não enviar imagens ou dados identificáveis a provedores externos antes de aprovar contratualmente e tecnicamente o tratamento desses dados.
- Toda saída de IA será identificada como sugestão não validada e exigirá revisão humana.
- O projeto não substitui avaliação médica nem está validado como dispositivo médico.

## Git

Este diretório foi preparado para ser o repositório principal do projeto. Crie um repositório vazio no GitHub e execute:

```powershell
git init
git add .
git commit -m "chore: initialize VOXES AI IMAGING foundation"
git branch -M main
git remote add origin URL_DO_REPOSITORIO
git push -u origin main
```

Substitua `URL_DO_REPOSITORIO` pela URL real do repositório criado no GitHub.

## Convenções

- API versionada em `/api/v1`.
- Configurações via variáveis de ambiente.
- Segredos nunca ficam no código.
- Conectores e provedores de IA implementados por interfaces/adaptadores.
- Mudanças de banco por migrações versionadas.
- Testes automatizados para cada fluxo.
