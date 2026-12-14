"""
Lê os arquivos JSON que o Spotify manda e transforma cada linha em um Registro.

Deixei a leitura numa classe separada de propósito: se um dia o Spotify mudar
o formato dos arquivos (ou se eu quiser ler de outro lugar), só esta classe
precisa mudar. O resto do programa nem fica sabendo.
"""

import json
from datetime import datetime
from pathlib import Path

from src.registro import Registro, RegistroMusica, RegistroPodcast


class CarregadorSpotify:
    """Procura todos os `Streaming_History_Audio_*.json` de uma pasta e lê."""

    def __init__(self, pasta: str):
        self._pasta = Path(pasta)

    def carregar(self) -> list[Registro]:
        arquivos = sorted(self._pasta.glob("Streaming_History_Audio_*.json"))
        if not arquivos:
            raise FileNotFoundError(
                f"Não achei nenhum arquivo de histórico em '{self._pasta}'. "
                "Confere se os JSON do Spotify estão nessa pasta?"
            )

        registros = []
        for arquivo in arquivos:
            with open(arquivo, encoding="utf-8") as f:
                for item in json.load(f):
                    registro = self._converter(item)
                    if registro is not None:
                        registros.append(registro)
        return registros

    def _converter(self, item: dict) -> Registro | None:
        """Pega um item do JSON e devolve uma música, um podcast ou None."""
        # O Spotify grava a data em UTC com um "Z" no final.
        # Troco o "Z" por "+00:00" porque é o formato que o Python entende.
        data = datetime.fromisoformat(item["ts"].replace("Z", "+00:00"))
        ms = item.get("ms_played", 0)

        # Se tem nome de faixa, é música
        if item.get("master_metadata_track_name"):
            return RegistroMusica(
                data,
                ms,
                artista=item.get("master_metadata_album_artist_name") or "Desconhecido",
                faixa=item["master_metadata_track_name"],
                album=item.get("master_metadata_album_album_name") or "",
            )

        # Se tem nome de episódio, é podcast
        if item.get("episode_name"):
            return RegistroPodcast(
                data,
                ms,
                programa=item.get("episode_show_name") or "Desconhecido",
                episodio=item["episode_name"],
            )

        # Sobrou o que não tem nome nenhum (audiobook, faixa local, item
        # corrompido...). Como não dá pra saber o que é, a gente ignora.
        return None
