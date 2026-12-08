# Roadmap

## Etapa 1 — Fundação local (este pacote)
- Estrutura do repositório
- FastAPI e health check
- Docker Compose com PostgreSQL, Redis e Orthanc
- Configuração por ambiente
- Testes iniciais

## Etapa 2 — Gateway DICOM
- Conectar ao Orthanc local
- Listar estudos/séries/instâncias
- Importar estudo de teste
- Validar completude e modalidade
- Preparar pipeline sem enviar dados a provedores

## Etapa 3 — Provedores de IA e experimento RX
- Definir política de privacidade e conjunto de testes
- Criar adaptadores de provedores
- Implementar análise experimental de RX de tórax
- Comparar resultados em protocolo de avaliação aprovado
- Registrar custo, latência, versão e resposta

## Etapa 4 — Resultados e revisão
- Resultado JSON versionado
- Interface de revisão
- Correção médica e auditoria

## Etapa 5 — Knowledge Base e avaliação
- Curadoria de dados autorizados
- Separação entre treino, validação e teste
- Métricas por achado e modalidade
- Processo de aprovação de versões

## Etapa 6 — Preparação para produção
- Segurança, multi-instituição e observabilidade
- Filas e workers
- Integração com PACS externos
- Avaliação regulatória, clínica e contratual
- Deploy controlado na Hetzner
