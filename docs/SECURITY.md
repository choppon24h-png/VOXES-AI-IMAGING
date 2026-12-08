# Segurança e privacidade — requisitos

Este repositório é uma base de desenvolvimento local, não uma implantação clínica pronta.

Antes de utilizar dados reais ou disponibilizar o serviço:
- Definir controlador, operador, finalidades e bases legais LGPD.
- Formalizar contratos com provedores de IA e avaliar transferência internacional.
- Desidentificar dados quando aplicável e proteger os identificadores remanescentes.
- Implementar autenticação forte, autorização por instituição e segregação de tenant.
- Usar TLS, criptografia em repouso, gestão de chaves e rotação de segredos.
- Definir retenção, descarte, backup e resposta a incidentes.
- Registrar acesso, envio a provedores, versão de modelo e alterações.
- Fazer avaliação de segurança e privacidade.
- Avaliar enquadramento e regularização ANVISA antes de uso assistencial/comercial.

Não coloque dados de pacientes, arquivos DICOM reais, senhas ou chaves de API no Git.
