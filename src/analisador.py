"""
As contas do app. Cada análise é uma classe, e todas têm o método `analisar()`.

Isso é polimorfismo: o app só chama `analisar()` e cada classe resolve do seu
jeito. Se eu quiser inventar uma análise nova, é só criar mais uma filha,
sem mexer no resto.
"""

from abc import ABC, abstractmethod

import pandas as pd

from src.historico import Historico

# O Spotify salva tudo em UTC (horário de Londres). Sem converter, alguém que
# ouve música às 22h no Brasil ia aparecer ouvindo à 1h da manhã.
FUSO = "America/Sao_Paulo"


class Analisador(ABC):
    def __init__(self, historico: Historico):
        self._df = historico.para_dataframe()
        if not self._df.empty:
            self._df["data_hora"] = self._df["data_hora"].dt.tz_convert(FUSO)

    @abstractmethod
    def analisar(self) -> pd.DataFrame:
        """Devolve uma tabela com o resultado da análise."""


class AnalisadorArtistas(Analisador):
    """Quem você mais ouviu."""

    def __init__(self, historico: Historico, n: int = 10):
        super().__init__(historico)
        self._n = n

    def analisar(self) -> pd.DataFrame:
        return (
            self._df.groupby("artista")["minutos"]
            .sum()
            .sort_values(ascending=False)
            .head(self._n)
            .reset_index()
        )


class AnalisadorHorarios(Analisador):
    """Em que dia e hora você mais ouve música (vira o mapa de calor)."""

    def analisar(self) -> pd.DataFrame:
        df = self._df.copy()
        df["hora"] = df["data_hora"].dt.hour
        df["dia_semana"] = df["data_hora"].dt.dayofweek  # 0 = segunda
        return df.groupby(["dia_semana", "hora"])["minutos"].sum().reset_index()


class AnalisadorEvolucao(Analisador):
    """Quanto você ouviu em cada mês."""

    def analisar(self) -> pd.DataFrame:
        df = self._df.copy()
        df["mes"] = df["data_hora"].dt.strftime("%Y-%m")
        return df.groupby("mes")["minutos"].sum().reset_index()
