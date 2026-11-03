"""Gráficos Plotly. Recebe DataFrames prontos dos Analisadores."""
import pandas as pd
import plotly.express as px
from plotly.graph_objects import Figure


class Visualizador:
    def grafico_top_artistas(self, df: pd.DataFrame) -> Figure:
        return px.bar(df, x="minutos", y="artista", orientation="h",
                      title="Top artistas (minutos ouvidos)")

    def grafico_evolucao(self, df: pd.DataFrame) -> Figure:
        return px.line(df, x="mes", y="minutos", title="Minutos ouvidos por mês")

    def grafico_heatmap_horarios(self, df: pd.DataFrame) -> Figure:
        tabela = df.pivot(index="dia_semana", columns="hora", values="minutos").fillna(0)
        return px.imshow(tabela, labels=dict(x="Hora", y="Dia da semana", color="Minutos"),
                         title="Quando você ouve música")
