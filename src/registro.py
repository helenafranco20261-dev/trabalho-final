"""Classes que representam UMA reprodução do histórico do Spotify.

Decisão de OO: `Registro` é abstrata e guarda o que é comum (data/hora e
duração). Cada tipo de conteúdo (música, podcast) herda e define o que muda.
"""
from abc import ABC, abstractmethod
from datetime import datetime


class Registro(ABC):
    """Reprodução genérica. Não pode ser instanciada diretamente."""

    # Reproduções com menos que isso são consideradas "puladas"
    LIMITE_PULADA_MS = 30_000

    def __init__(self, data_hora: datetime, ms_tocados: int):
        if ms_tocados < 0:
            raise ValueError("ms_tocados não pode ser negativo")
        # Atributos "privados" (encapsulamento): acesso via @property
        self._data_hora = data_hora
        self._ms_tocados = ms_tocados

    @property
    def data_hora(self) -> datetime:
        return self._data_hora

    @property
    def ms_tocados(self) -> int:
        return self._ms_tocados

    @property
    def minutos(self) -> float:
        return self._ms_tocados / 60_000

    @property
    def foi_pulada(self) -> bool:
        return self._ms_tocados < self.LIMITE_PULADA_MS

    @abstractmethod
    def categoria(self) -> str:
        """Ex.: 'musica' ou 'podcast'. Cada filha implementa a sua."""

    @abstractmethod
    def resumo(self) -> str:
        """Texto curto descrevendo a reprodução."""

    def para_dict(self) -> dict:
        """Converte para dicionário (usado para montar o DataFrame)."""
        return {
            "data_hora": self._data_hora,
            "minutos": self.minutos,
            "categoria": self.categoria(),
            "pulada": self.foi_pulada,
        }


class RegistroMusica(Registro):
    def __init__(self, data_hora, ms_tocados, artista: str, faixa: str, album: str):
        super().__init__(data_hora, ms_tocados)
        self._artista = artista
        self._faixa = faixa
        self._album = album

    @property
    def artista(self) -> str:
        return self._artista

    def categoria(self) -> str:
        return "musica"

    def resumo(self) -> str:
        return f"{self._faixa} - {self._artista}"

    def para_dict(self) -> dict:
        d = super().para_dict()
        d.update({"artista": self._artista, "titulo": self._faixa, "album": self._album})
        return d


class RegistroPodcast(Registro):
    def __init__(self, data_hora, ms_tocados, programa: str, episodio: str):
        super().__init__(data_hora, ms_tocados)
        self._programa = programa
        self._episodio = episodio

    def categoria(self) -> str:
        return "podcast"

    def resumo(self) -> str:
        return f"{self._episodio} ({self._programa})"

    def para_dict(self) -> dict:
        d = super().para_dict()
        # Usa a mesma coluna 'artista' para o programa, facilitando os rankings
        d.update({"artista": self._programa, "titulo": self._episodio, "album": None})
        return d
