"""App Streamlit. Rode com: streamlit run app.py"""
import streamlit as st

from src.carregador import CarregadorSpotify
from src.historico import Historico
from src.analisador import AnalisadorArtistas, AnalisadorEvolucao, AnalisadorHorarios
from src.visualizador import Visualizador

st.title("Meu Spotify em Números")

pasta = st.text_input("Pasta com os arquivos JSON", "dados/pessoa_a")

if st.button("Carregar"):
    try:
        historico = Historico(CarregadorSpotify(pasta).carregar()).sem_puladas()
    except FileNotFoundError as erro:
        st.error(str(erro))
        st.stop()

    viz = Visualizador()
    aba1, aba2, aba3 = st.tabs(["Top artistas", "Evolução", "Horários"])
    with aba1:
        st.plotly_chart(viz.grafico_top_artistas(AnalisadorArtistas(historico).analisar()))
    with aba2:
        st.plotly_chart(viz.grafico_evolucao(AnalisadorEvolucao(historico).analisar()))
    with aba3:
        st.plotly_chart(viz.grafico_heatmap_horarios(AnalisadorHorarios(historico).analisar()))
# TODO: comparação entre dois perfis
