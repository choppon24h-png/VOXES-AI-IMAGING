from abc import ABC, abstractmethod
from typing import Any


class ImagingModelAdapter(ABC):
    \"\"\"Contrato comum para provedores/modelos de análise de imagem.

    Implementações futuras devem declarar modalidades e tarefas suportadas,
    limites de entrada, versão do modelo e formato de saída.
    \"\"\"

    @abstractmethod
    async def analyze(self, study_context: dict[str, Any]) -> dict[str, Any]:
        \"\"\"Retorna uma sugestão estruturada, nunca um laudo assinado.\"\"\"
        raise NotImplementedError
