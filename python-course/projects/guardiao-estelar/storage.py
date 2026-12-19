"""Leitura e escrita do recorde em JSON."""

import json
from pathlib import Path

from config import ARQUIVO_RECORDE


def carregar_recorde(caminho: Path = ARQUIVO_RECORDE) -> int:
    """Lê o recorde salvo; retorna 0 se o arquivo não existir ou for inválido."""
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
        return max(0, int(dados.get("recorde", 0)))
    except (OSError, ValueError, TypeError, AttributeError):
        return 0


def salvar_recorde(recorde: int, caminho: Path = ARQUIVO_RECORDE) -> bool:
    """Grava o recorde em JSON; retorna False se não for possível."""
    try:
        conteudo = json.dumps({"recorde": int(recorde)}, indent=2)
        caminho.write_text(conteudo, encoding="utf-8")
        return True
    except OSError:
        return False
