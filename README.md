# Spotify Wrapped Próprio

App em Python que lê o **histórico de streaming estendido do Spotify** e mostra
estatísticas e gráficos interativos (top artistas, horários de pico, evolução
mensal e comparação entre dois perfis).

## Como rodar

1. Instale o Python 3.10+.
2. Clone o repositório e entre na pasta:
   ```
   git clone <URL-DO-REPOSITORIO>
   cd spotify-wrapped
   ```
3. (Opcional) crie um ambiente virtual: `python -m venv .venv` e ative-o.
4. Instale as dependências: `pip install -r requirements.txt`
5. Coloque os arquivos `Streaming_History_Audio_*.json` na pasta `dados/`
   (uma subpasta por pessoa, ex.: `dados/pessoa_a/` e `dados/pessoa_b/`).
6. Rode o app: `streamlit run app.py`
7. Rode os testes: `pytest`

## Estrutura e decisões de OO

| Arquivo | Classes | Papel |
|---|---|---|
| `src/registro.py` | `Registro` (abstrata), `RegistroMusica`, `RegistroPodcast` | Uma reprodução (herança + polimorfismo) |
| `src/carregador.py` | `CarregadorSpotify` | Lê o JSON e cria objetos `Registro` |
| `src/historico.py` | `Historico`, `Perfil` | Coleção de registros (composição) |
| `src/analisador.py` | `Analisador` (abstrata) e filhas | Cálculos com Pandas (polimorfismo) |
| `src/visualizador.py` | `Visualizador` | Gráficos Plotly |
| `app.py` | - | Interface Streamlit |

## Divisão de tarefas

- **Pessoa A:** TODO
- **Pessoa B:** TODO

## Aprendizados

TODO: o que deu certo, o que deu errado, o que aprendemos.
