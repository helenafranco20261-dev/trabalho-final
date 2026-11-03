"""Coleções de registros: `Historico` (lista de reproduções) e `Perfil` (pessoa)."""
from datetime import datetime

import pandas as pd

from src.registro import Registro


class Historico:
    """Guarda vários `Registro` (composição) e sabe virar DataFrame."""

    def __init__(self, registros: list[Registro]):
        self._registros = list(registros)

    def __len__(self) -> int:
        return len(self._registros)

    def filtrar_por_periodo(self, inicio: datetime, fim: datetime) -> "Historico":
        """Devolve um NOVO Historico só com o período pedido."""
        filtrados = [r for r in self._registros if inicio <= r.data_hora <= fim]
        return Historico(filtrados)

    def sem_puladas(self) -> "Historico":
        return Historico([r for r in self._registros if not r.foi_pulada])

    def para_dataframe(self) -> pd.DataFrame:
        df = pd.DataFrame([r.para_dict() for r in self._registros])
        if not df.empty:
            df["data_hora"] = pd.to_datetime(df["data_hora"], utc=True)
        return df


class Perfil:
    """Uma pessoa e seu histórico (composição)."""

    def __init__(self, nome: str, historico: Historico):
        self.nome = nome
        self.historico = historico

    def comparar(self, outro: "Perfil") -> pd.DataFrame:
        """TODO: comparar os dois perfis (minutos totais, artistas em comum...)."""
        raise NotImplementedError
