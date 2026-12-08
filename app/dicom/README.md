# DICOM Gateway

Responsável por conectar o VOXES AI IMAGING a Orthanc e a outros PACS.

Diretrizes:
- Não assumir que todo exame é uma única imagem.
- Preservar Study/Series/SOP Instance UID conforme política de privacidade.
- Validar modalidade, anatomia, número de séries e integridade.
- Não encaminhar estudos incompletos para interpretação.
- Implementar autenticação e TLS nos conectores de produção.
- O armazenamento local de desenvolvimento não deve receber dados clínicos reais sem aprovação.
