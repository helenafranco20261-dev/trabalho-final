# 🎧 Meu Spotify em Números

Sabe o Spotify Wrapped, que aparece todo fim de ano? Ele só mostra os últimos
12 meses. Este projeto faz um **Wrapped da sua história musical inteira**:
pega o histórico completo que o Spotify guarda sobre você e transforma em
números e gráficos.

O app mostra:

- **Os números principais:** minutos ouvidos, quantas músicas tocaram, quantos artistas diferentes e o seu favorito
- **Top artistas:** quem mais tocou no seu fone, desde sempre
- **Mês a mês:** como o seu tempo ouvindo música mudou ao longo dos anos
- **Horários:** um mapa de calor com os dias e as horas em que você mais dá o play
- **Comparar:** coloca o seu histórico lado a lado com o de outra pessoa e mostra os artistas que vocês dois curtem

Feito em Python com **Pandas** (para as contas), **Plotly** (para os gráficos)
e **Streamlit** (para a interface).

---

## 🚀 Como rodar

### 1. Peça os seus dados ao Spotify

1. Entre em [spotify.com](https://www.spotify.com), vá em **Conta → Privacidade da conta**.
2. Marque **Histórico de streaming estendido** e peça os dados.
3. O Spotify manda um e-mail com um `.zip` (pode demorar alguns dias).
4. Dentro dele estão os arquivos `Streaming_History_Audio_*.json`. São esses que o app usa.

### 2. Instale o projeto

Você precisa do **Python 3.10 ou mais novo**. No terminal (pode ser o terminal do VS Code):

```bash
git clone https://github.com/sgcclara1-dotcom/trabalho-final.git
cd trabalho-final
```

Crie um ambiente virtual. É opcional, mas evita bagunçar o seu Python:

```bash
python -m venv .venv
```

Ative o ambiente:

| Sistema | Comando |
|---|---|
| Windows | `.venv\Scripts\activate` |
| Mac / Linux | `source .venv/bin/activate` |

Instale as bibliotecas:

```bash
pip install -r requirements.txt
```

### 3. Coloque os seus dados na pasta `dados/`

Crie uma subpasta por pessoa e jogue os JSON lá dentro:

```
dados/
├── pessoa_a/
│   ├── Streaming_History_Audio_2022-2023_0.json
│   └── Streaming_History_Audio_2023-2024_1.json
└── pessoa_b/          ← só se você quiser comparar com alguém
    └── ...
```

> 🔒 A pasta `dados/` está no `.gitignore`, então os seus dados **nunca** sobem
> para o GitHub.

### 4. Rode o app

```bash
streamlit run app.py
```

O navegador abre sozinho em `http://localhost:8501`. Se a sua pasta tiver
outro nome, é só trocar o caminho na barra lateral.

### 5. (Opcional) Rode os testes

```bash
pytest
```

---

## 🧱 Como o código está organizado

```
app.py               → a interface (Streamlit)
src/
├── registro.py      → uma reprodução (música ou podcast)
├── carregador.py    → lê os JSON do Spotify
├── historico.py     → a lista de reproduções e o perfil da pessoa
├── analisador.py    → as contas (top artistas, horários, mês a mês)
└── visualizador.py  → os gráficos
tests/               → testes automáticos com pytest
```

### Decisões de orientação a objetos

| Arquivo | Classes | Por que assim |
|---|---|---|
| `registro.py` | `Registro` (abstrata), `RegistroMusica`, `RegistroPodcast` | **Herança:** tudo que toca tem data e duração (fica na mãe), e o que muda fica nas filhas. **Encapsulamento:** os atributos são lidos por `@property`. |
| `carregador.py` | `CarregadorSpotify` | Isola a leitura do JSON. Se o formato do Spotify mudar, só esta classe muda. |
| `historico.py` | `Historico`, `Perfil` | **Composição:** um `Historico` tem vários `Registro`, e um `Perfil` tem um `Historico`. |
| `analisador.py` | `Analisador` (abstrata) e as filhas | **Polimorfismo:** o app só chama `analisar()`, e cada filha faz uma conta diferente. |
| `visualizador.py` | `Visualizador` | Separa o desenho dos gráficos das contas. |

### Alguns detalhes

- **Músicas puladas:** o que tocou menos de 30 segundos não entra na conta (é o mesmo critério do Spotify).
- **Fuso horário:** o Spotify grava tudo em UTC. O app converte para o horário de Brasília, senão quem ouve música às 22h ia aparecer ouvindo à 1h da manhã.
- **Fonte:** a interface usa a [Bricolage Grotesque](https://fonts.google.com/specimen/Bricolage+Grotesque), do Google Fonts. Para trocar, edite o bloco `<style>` no começo do `app.py` e a constante `FONTE` em `src/visualizador.py`.

---

## 👥 Divisão de tarefas

O trabalho foi dividido em três partes do mesmo tamanho, uma para cada pessoa.
As decisões de orientação a objetos e o diagrama de classes foram feitos em
conjunto, e cada uma revisou o código das outras antes de juntar tudo.

| Quem | Parte principal | Arquivos |
|---|---|---|
| **Maria Fernanda** | Leitura e modelagem dos dados: entender o formato do JSON do Spotify, montar a hierarquia `Registro` → `RegistroMusica` / `RegistroPodcast` e o carregador | `src/registro.py`, `src/carregador.py`, `tests/test_registro.py` |
| **Clara** | Análises com Pandas: `Historico`, `Perfil` e os analisadores (top artistas, mês a mês, horários), incluindo a conversão de fuso horário e a comparação entre duas pessoas | `src/historico.py`, `src/analisador.py`, `tests/test_historico.py` |
| **Helena** | Interface e visual: o app em Streamlit, os gráficos em Plotly, a identidade visual (fonte e cores) e a documentação | `app.py`, `src/visualizador.py`, `.streamlit/`, `README.md` |

## 💡 Aprendizados

**O que deu certo**
- Dividir o código em classes com uma responsabilidade cada deixou o trabalho em grupo muito mais fácil: cada uma mexia no seu arquivo sem quebrar o das outras.
- O polimorfismo dos analisadores valeu a pena: para criar uma análise nova, bastava escrever mais uma classe com `analisar()`, sem mexer no app.
- O Streamlit permitiu fazer uma interface bonita sem precisar aprender HTML e JavaScript.

**O que deu errado (e como a gente resolveu)**
- Os horários estavam errados no começo: parecia que a gente ouvia música de madrugada. Descobrimos que o Spotify grava tudo em UTC e passamos a converter para o horário de Brasília.
- Músicas puladas em poucos segundos estavam inflando os rankings. Usamos o mesmo critério do Spotify (menos de 30 segundos não conta).
- Alguns itens do histórico não têm nome nenhum (audiobooks, arquivos locais). O carregador quebrava com eles até a gente decidir ignorá-los.
- O app recarregava os dados toda vez que trocávamos de aba. Resolvemos com o cache do Streamlit (`st.cache_data`).

**O que a gente aprendeu**
- Orientação a objetos na prática: herança, encapsulamento, composição e polimorfismo em um projeto de verdade, e não só em exercício.
- Pandas para agrupar e somar dados (`groupby`, `pivot`, `concat`).
- Que dados reais são bagunçados, e que boa parte do trabalho é limpar e entender os dados antes de analisar.
- Git e GitHub para trabalhar em três pessoas no mesmo código, e o `.gitignore` para não publicar dados pessoais.
- Testes automáticos com `pytest`, que pegaram erros antes de chegarem ao app.
