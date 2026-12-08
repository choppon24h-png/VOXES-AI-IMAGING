# Arquitetura — VOXES AI IMAGING

## Princípios

1. Independência de PACS: Orthanc é o primeiro conector, não uma dependência do domínio.
2. API-first: toda capacidade relevante deve poder ser consumida por API autenticada.
3. Model-agnostic: provedores são adaptadores substituíveis.
4. Human-in-the-loop: resultados de IA são rascunhos/sugestões e exigem revisão profissional.
5. Auditabilidade: registrar origem do exame, modelo/versão, parâmetros, tempos e resultado.
6. Segurança por padrão: menor privilégio, isolamento por instituição, criptografia e gestão de segredos.
7. Processamento assíncrono: estudos podem ser grandes e não devem bloquear requisições HTTP.
8. Reprodutibilidade: versionar código, configurações não secretas, modelos e protocolos de avaliação.

## Separação lógica

- API: autenticação, clientes, estudos, jobs e resultados.
- DICOM Gateway: entrada e saída DICOM/DICOMweb.
- Study Processor: validação, inventário de séries e preparação.
- AI Router: seleção de adaptadores por modalidade/tarefa.
- Model Adapters: provedores externos e modelos locais.
- Report Builder: saída estruturada e rastreável.
- Knowledge Base: dados autorizados para avaliação e eventual treinamento.
- Audit/Billing: trilha de auditoria e medição de consumo.

## Regra de segurança clínica

Nenhum resultado gerado por IA pode ser tratado como laudo definitivo ou comunicado como diagnóstico confirmado. A interface e a API devem identificar claramente o resultado como não revisado até a aprovação de profissional habilitado.
