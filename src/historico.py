"""
`Historico` é a lista de tudo que a pessoa ouviu.
`Perfil` junta um nome com um histórico, pra dar pra comparar duas pessoas.

Os dois usam composição: um Historico TEM vários Registros, e um Perfil TEM
um Historico.
"""

from datetime import datetime

import pandas as pd

from src.registro import Registro


class Historico:
    """Guarda vários Registros e sabe virar uma tabela do Pandas."""

    def __init__(self, registros: list[Registro]):
        # Faço uma cópia da lista pra ninguém de fora mexer nela sem querer.
        self._registros = list(registros)

    def __len__(self) -> int:
        return len(self._registros)

    def filtrar_por_periodo(self, inicio: datetime, fim: datetime) -> "Historico":
        """Devolve um Historico NOVO só com o que tocou entre as duas datas.
        O original continua intacto."""
        filtrados = [r for r in self._registros if inicio <= r.data_hora <= fim]
        return Historico(filtrados)

    def sem_puladas(self) -> "Historico":
        """Tira as músicas que a pessoa pulou nos primeiros 30 segundos."""
        return Historico([r for r in self._registros if not r.foi_pulada])

    def para_dataframe(self) -> pd.DataFrame:
        df = pd.DataFrame([r.para_dict() for r in self._registros])
        if not df.empty:
            df["data_hora"] = pd.to_datetime(df["data_hora"], utc=True)
        return df


class Perfil:
    """Uma pessoa e o histórico dela."""

    def __init__(self, nome: str, historico: Historico):
        self.nome = nome
        self.historico = historico

    def numeros(self) -> dict:
        """Os números principais do perfil, tipo a capa de um Wrapped."""
        df = self.historico.para_dataframe()
        if df.empty:
            return {
                "Minutos ouvidos": 0,
                "Reproduções": 0,
                "Artistas diferentes": 0,
                "Artista favorito": "-",
            }

        favorito = df.groupby("artista")["minutos"].sum().idxmax()
        return {
            "Minutos ouvidos": round(df["minutos"].sum()),
            "Reproduções": len(df),
            "Artistas diferentes": df["artista"].nunique(),
            "Artista favorito": favorito,
        }

    def artistas_em_comum(self, outro: "Perfil", n: int = 10) -> pd.DataFrame:
        """Os artistas que as duas pessoas ouvem, ordenados pela soma dos minutos."""
        meus = self.historico.para_dataframe().groupby("artista")["minutos"].sum()
        dele = outro.historico.para_dataframe().groupby("artista")["minutos"].sum()

        # O inner join só mantém os artistas que aparecem nos dois lados.
        juntos = pd.concat([meus, dele], axis=1, join="inner")
        juntos.columns = [self.nome, outro.nome]
        juntos["total"] = juntos.sum(axis=1)

        return (
            juntos.sort_values("total", ascending=False)
            .head(n)
            .drop(columns="total")
            .round(0)
            .reset_index()
        )

    def comparar(self, outro: "Perfil") -> pd.DataFrame:
        """Uma tabela lado a lado com os números das duas pessoas."""
        return pd.DataFrame({
            self.nome: self.numeros(),
            outro.nome: outro.numeros(),
        })
