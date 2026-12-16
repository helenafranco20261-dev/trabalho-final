"""
Pra rodar:  streamlit run app.py
"""

import streamlit as st

from src.analisador import AnalisadorArtistas, AnalisadorEvolucao, AnalisadorHorarios
from src.carregador import CarregadorUpload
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

    /* Título principal */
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


@st.cache_data(show_spinner="Lendo seu histórico...", max_entries=10, ttl=3600)
def carregar_historico(arquivos: list) -> Historico:
    """Lê os arquivos enviados e guarda o resultado por até uma hora."""
    return Historico(CarregadorUpload(arquivos).carregar()).sem_puladas()


def criar_perfil(nome: str, arquivos: list) -> Perfil:
    """Monta o perfil, ou mostra o erro e para o app."""
    try:
        historico = carregar_historico(arquivos)
    except (ValueError, KeyError, TypeError, AttributeError):
        st.error("Não consegui ler. Envie os arquivos `Streaming_History_Audio_*.json` do Spotify.")
        st.stop()
    if len(historico) == 0:
        st.error("Não há reproduções com 30 segundos ou mais nesses arquivos.")
        st.stop()
    return Perfil(nome, historico)


def mostrar_numeros(perfil: Perfil):
    """Os quatro números grandes do topo, tipo a capa do Wrapped."""
    colunas = st.columns([1, 1, 1, 1.5])
    for coluna, (nome, valor) in zip(colunas, perfil.numeros().items()):
        if isinstance(valor, int):
            valor = f"{valor:,}".replace(",", ".")  # 12345 -> 12.345
        coluna.metric(nome, valor)


# Barra lateral: de onde vêm os dados
with st.sidebar:
    st.header("Seus dados")
    nome_a = st.text_input("Seu nome", "Eu")
    arquivos_a = st.file_uploader("A pasta com os seus dados do Spotify", type="json", accept_multiple_files="directory")

    st.divider()
    comparar = st.toggle("Comparar com outra pessoa")
    if comparar:
        nome_b = st.text_input("Nome da outra pessoa", "Amigo")
        arquivos_b = st.file_uploader("A pasta com os dados dela", type="json", accept_multiple_files="directory")

# Página principal
st.title("Meu Spotify em Números 🎧")
st.caption("Sua história musical inteira, e não só o último ano.")

if not arquivos_a:
    st.info("Na barra lateral, envie a pasta que o Spotify mandou (descompacte o .zip antes).")
    st.stop()

perfil_a = criar_perfil(nome_a, arquivos_a)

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
        if not arquivos_b:
            st.info("Envie na barra lateral a pasta da outra pessoa.")
            st.stop()
        perfil_b = criar_perfil(nome_b, arquivos_b)

        # astype(str) porque a tabela mistura números e nomes na mesma coluna
        st.dataframe(perfil_a.comparar(perfil_b).astype(str))

        em_comum = perfil_a.artistas_em_comum(perfil_b)
        if em_comum.empty:
            st.write("Vocês não têm nenhum artista em comum. Que gostos diferentes!")
        else:
            st.plotly_chart(viz.grafico_comparacao(em_comum))