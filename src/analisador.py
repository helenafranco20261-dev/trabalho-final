"""Análises sobre um Historico. Todas as classes têm o método `analisar()`.

Decisão de OO: polimorfismo. O app chama `analisador.analisar()` sem saber
qual análise está sendo feita; cada filha resolve do seu jeito.
"""
from abc import ABC, abstractmethod

import pandas as pd

from src.historico import Historico


class Analisador(ABC):
    def __init__(self, historico: Historico):
        self._df = historico.para_dataframe()

    @abstractmethod
    def analisar(self) -> pd.DataFrame:
        """Devolve um DataFrame com o resultado da análise."""


class AnalisadorArtistas(Analisador):
    def __init__(self, historico: Historico, n: int = 10):
        super().__init__(historico)
        self._n = n

    def analisar(self) -> pd.DataFrame:
        """Top N artistas por minutos ouvidos."""
        return (self._df.groupby("artista")["minutos"].sum()
                .sort_values(ascending=False).head(self._n)
                .reset_index())


class AnalisadorHorarios(Analisador):
    def analisar(self) -> pd.DataFrame:
        """Minutos por dia da semana x hora do dia (para o mapa de calor)."""
        # TODO: considerar fuso horário (o Spotify grava em UTC)
        df = self._df.copy()
        df["hora"] = df["data_hora"].dt.hour
        df["dia_semana"] = df["data_hora"].dt.dayofweek
        return df.groupby(["dia_semana", "hora"])["minutos"].sum().reset_index()


class AnalisadorEvolucao(Analisador):
    def analisar(self) -> pd.DataFrame:
        """Minutos ouvidos por mês."""
        df = self._df.copy()
        df["mes"] = df["data_hora"].dt.strftime("%Y-%m")
        return df.groupby("mes")["minutos"].sum().reset_index()
