"""
Cada "Registro" é UMA vez que alguém deu play em alguma coisa no Spotify.

A ideia aqui foi usar herança: tudo que toca no Spotify tem uma data/hora e
um tempo tocado, então isso fica na classe mãe (`Registro`). O que muda entre
uma música e um podcast (artista, álbum, programa, episódio...) fica nas
classes filhas.
"""

from abc import ABC, abstractmethod
from datetime import datetime


class Registro(ABC):
    """Uma reprodução qualquer. É abstrata, então não dá pra criar direto:
    sempre vai ser uma música ou um podcast."""

    # Se tocou menos de 30 segundos, a gente considera que a pessoa pulou.
    # (É o mesmo critério que o próprio Spotify usa pra contar um play.)
    LIMITE_PULADA_MS = 30_000

    def __init__(self, data_hora: datetime, ms_tocados: int):
        if ms_tocados < 0:
            raise ValueError("ms_tocados não pode ser negativo")

        # O "_" na frente avisa que esses atributos são internos.
        # Quem estiver de fora lê pelas @property lá embaixo (encapsulamento).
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
        # O Spotify guarda tudo em milissegundos; minuto é mais fácil de ler.
        return self._ms_tocados / 60_000

    @property
    def foi_pulada(self) -> bool:
        return self._ms_tocados < self.LIMITE_PULADA_MS

    @abstractmethod
    def categoria(self) -> str:
        """'musica' ou 'podcast'. Cada filha responde a sua."""

    @abstractmethod
    def resumo(self) -> str:
        """Um textinho curto dizendo o que tocou."""

    def para_dict(self) -> dict:
        """Vira um dicionário, que depois vira uma linha da tabela do Pandas."""
        return {
            "data_hora": self._data_hora,
            "minutos": self.minutos,
            "categoria": self.categoria(),
            "pulada": self.foi_pulada,
        }


class RegistroMusica(Registro):
    """Uma música que tocou."""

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
        # Aproveita o que a mãe já monta e só acrescenta o que é de música.
        dados = super().para_dict()
        dados.update({
            "artista": self._artista,
            "titulo": self._faixa,
            "album": self._album,
        })
        return dados


class RegistroPodcast(Registro):
    """Um episódio de podcast que tocou."""

    def __init__(self, data_hora, ms_tocados, programa: str, episodio: str):
        super().__init__(data_hora, ms_tocados)
        self._programa = programa
        self._episodio = episodio

    def categoria(self) -> str:
        return "podcast"

    def resumo(self) -> str:
        return f"{self._episodio} ({self._programa})"

    def para_dict(self) -> dict:
        dados = super().para_dict()
        # O nome do programa vai na mesma coluna "artista" das músicas.
        # Assim o ranking de "quem você mais ouviu" funciona pros dois.
        dados.update({
            "artista": self._programa,
            "titulo": self._episodio,
            "album": None,
        })
        return dados
