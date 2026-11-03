"""Leitura dos arquivos JSON do Spotify e criação dos objetos Registro."""
import json
from datetime import datetime
from pathlib import Path

from src.registro import Registro, RegistroMusica, RegistroPodcast


class CarregadorSpotify:
    """Lê todos os `Streaming_History_Audio_*.json` de uma pasta.

    Mantém o parsing separado das outras classes: se o Spotify mudar o
    formato (ou quisermos outra fonte), só esta classe precisa mudar.
    """

    def __init__(self, pasta: str):
        self._pasta = Path(pasta)

    def carregar(self) -> list[Registro]:
        registros = []
        arquivos = sorted(self._pasta.glob("Streaming_History_Audio_*.json"))
        if not arquivos:
            raise FileNotFoundError(f"Nenhum arquivo de histórico em {self._pasta}")
        for arquivo in arquivos:
            with open(arquivo, encoding="utf-8") as f:
                for item in json.load(f):
                    registro = self._converter(item)
                    if registro is not None:
                        registros.append(registro)
        return registros

    def _converter(self, item: dict) -> Registro | None:
        """Transforma um item do JSON em Registro (ou None se inválido)."""
        data = datetime.fromisoformat(item["ts"].replace("Z", "+00:00"))
        ms = item.get("ms_played", 0)

        if item.get("master_metadata_track_name"):
            return RegistroMusica(
                data, ms,
                artista=item.get("master_metadata_album_artist_name") or "Desconhecido",
                faixa=item["master_metadata_track_name"],
                album=item.get("master_metadata_album_album_name") or "",
            )
        if item.get("episode_name"):
            return RegistroPodcast(
                data, ms,
                programa=item.get("episode_show_name") or "Desconhecido",
                episodio=item["episode_name"],
            )
        return None  # TODO: decidir o que fazer com audiobooks/itens sem nome
