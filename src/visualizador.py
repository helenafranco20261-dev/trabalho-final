"""
Os gráficos (feitos com Plotly). Recebe as tabelas prontas dos Analisadores e
só se preocupa em deixar tudo bonito.
"""

import pandas as pd
import plotly.express as px
from plotly.graph_objects import Figure

# Mesma fonte do resto do app, pra ficar tudo combinando
FONTE = "Bricolage Grotesque"
VERDE = "#1DB954"  # o verde do Spotify
DIAS = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]


class Visualizador:
    def _estilo(self, fig: Figure) -> Figure:
        """Aplica a fonte e o fundo transparente em qualquer gráfico."""
        fig.update_layout(
            font_family=FONTE,
            # o tema do Streamlit troca a fonte do título, então repito aqui
            title_font_family=FONTE,
            title_font_size=22,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(t=60, l=10, r=10, b=10),
        )
        return fig

    def grafico_top_artistas(self, df: pd.DataFrame) -> Figure:
        fig = px.bar(
            df,
            x="minutos",
            y="artista",
            orientation="h",
            title="Quem mais tocou no seu fone",
            labels={"minutos": "Minutos", "artista": ""},
            color_discrete_sequence=[VERDE],
        )
        # Coloca o número 1 em cima, e não lá embaixo
        fig.update_yaxes(autorange="reversed")
        return self._estilo(fig)

    def grafico_evolucao(self, df: pd.DataFrame) -> Figure:
        fig = px.line(
            df,
            x="mes",
            y="minutos",
            title="Seus minutos, mês a mês",
            labels={"mes": "", "minutos": "Minutos"},
            markers=True,
            color_discrete_sequence=[VERDE],
        )
        return self._estilo(fig)

    def grafico_heatmap_horarios(self, df: pd.DataFrame) -> Figure:
        # Transforma a lista em uma grade: linhas = dias, colunas = horas
        tabela = (
            df.pivot(index="dia_semana", columns="hora", values="minutos")
            .reindex(index=range(7), columns=range(24))
            .fillna(0)
        )
        tabela.index = DIAS

        fig = px.imshow(
            tabela,
            labels=dict(x="Hora do dia", y="", color="Minutos"),
            title="Quando você dá o play",
            color_continuous_scale=["#121212", VERDE],
            aspect="auto",
        )
        return self._estilo(fig)

    def grafico_comparacao(self, df: pd.DataFrame) -> Figure:
        """Barras lado a lado com os artistas que as duas pessoas ouvem."""
        longo = df.melt(id_vars="artista", var_name="pessoa", value_name="minutos")
        fig = px.bar(
            longo,
            x="minutos",
            y="artista",
            color="pessoa",
            orientation="h",
            barmode="group",
            title="Artistas que vocês dois curtem",
            labels={"minutos": "Minutos", "artista": "", "pessoa": ""},
            color_discrete_sequence=[VERDE, "#B49BFF"],
        )
        fig.update_yaxes(autorange="reversed")
        return self._estilo(fig)
