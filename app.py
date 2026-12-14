"""
Meu Spotify em Números: um Wrapped feito em casa, com a história inteira.

Pra rodar:  streamlit run app.py
"""

import streamlit as st

from src.analisador import AnalisadorArtistas, AnalisadorEvolucao, AnalisadorHorarios
from src.carregador import CarregadorSpotify
from src.historico import Historico, Perfil
from src.visualizador import Visualizador

st.set_page_config(page_title="Meu Spotify em Números", page_icon="🎧", layout="wide")


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,800&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=Monoton&display=swap');

    html, body, .stApp, p, label, input, textarea, button, li,
    h2, h3, h4, h5, h6,
    [data-testid="stMetricValue"], [data-testid="stMetricLabel"] {
        font-family: 'Bricolage Grotesque', sans-serif !important;
    }

    /* Título principal com cara de letreiro neon */
    h1 {
        font-family: 'Monoton', cursive !important;
        font-weight: 400 !important;
        color: #1DB954;
    }

    [data-testid="stMetricValue"] { font-weight: 800; }
    /* deixa o nome do artista quebrar linha em vez de virar "Taylor S..." */
    [data-testid="stMetricValue"] div { white-space: normal !important; }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner="Lendo seu histórico...")
def carregar_historico(pasta: str) -> Historico:
    """Lê a pasta só uma vez. Depois o Streamlit guarda o resultado na memória,
    então trocar de aba não faz ler tudo de novo."""
    return Historico(CarregadorSpotify(pasta).carregar()).sem_puladas()


def mostrar_numeros(perfil: Perfil):
    """Os quatro números grandes do topo, tipo a capa do Wrapped."""
    colunas = st.columns([1, 1, 1, 1.5])
    for coluna, (nome, valor) in zip(colunas, perfil.numeros().items()):
        if isinstance(valor, int):
            valor = f"{valor:,}".replace(",", ".")  # 12345 -> 12.345
        coluna.metric(nome, valor)


# --- Barra lateral: de onde vêm os dados -----------------------------------
with st.sidebar:
    st.header("Seus dados")
    nome_a = st.text_input("Seu nome", "Eu")
    pasta_a = st.text_input("Pasta com os seus JSON", "dados/pessoa_a")

    st.divider()
    comparar = st.toggle("Comparar com outra pessoa")
    if comparar:
        nome_b = st.text_input("Nome da outra pessoa", "Amigo")
        pasta_b = st.text_input("Pasta com os JSON dela", "dados/pessoa_b")

# --- Página principal ------------------------------------------------------
st.title("Meu Spotify em Números 🎧")
st.caption("Tipo o Wrapped, só que com a sua história inteira, e não só o último ano.")

try:
    perfil_a = Perfil(nome_a, carregar_historico(pasta_a))
except FileNotFoundError as erro:
    st.error(str(erro))
    st.info("Coloca os arquivos `Streaming_History_Audio_*.json` na pasta e recarrega a página.")
    st.stop()

mostrar_numeros(perfil_a)

viz = Visualizador()
nomes_abas = ["Top artistas", "Mês a mês", "Horários"]
if comparar:
    nomes_abas.append("Comparar")
abas = st.tabs(nomes_abas)

with abas[0]:
    st.plotly_chart(viz.grafico_top_artistas(AnalisadorArtistas(perfil_a.historico).analisar()))

with abas[1]:
    st.plotly_chart(viz.grafico_evolucao(AnalisadorEvolucao(perfil_a.historico).analisar()))

with abas[2]:
    st.plotly_chart(viz.grafico_heatmap_horarios(AnalisadorHorarios(perfil_a.historico).analisar()))

if comparar:
    with abas[3]:
        try:
            perfil_b = Perfil(nome_b, carregar_historico(pasta_b))
        except FileNotFoundError as erro:
            st.error(str(erro))
            st.stop()

        # astype(str) porque a tabela mistura números e nomes na mesma coluna
        st.dataframe(perfil_a.comparar(perfil_b).astype(str))

        em_comum = perfil_a.artistas_em_comum(perfil_b)
        if em_comum.empty:
            st.write("Vocês não têm nenhum artista em comum. Que gostos diferentes! 😅")
        else:
            st.plotly_chart(viz.grafico_comparacao(em_comum))
