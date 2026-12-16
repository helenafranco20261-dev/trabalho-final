# 🎧 Meu Spotify em Números

Chegou o final do ano, e junto dele um dos momentos mais aguardados por todos os fanáticos por música, o spotify wrapped. Mas uma coisa que percebemos é que ele é limitado, ele só utiliza os dados do último ano e não explora a nossa evolução musical, e por isso, criamos o Meu Spotify em Números, um app que explora verdadeiramente a sua história musical a fundo.

O app mostra:

- **Os números principais:** minutos ouvidos, quantas músicas tocaram, quantos artistas diferentes e o seu favorito
- **Top artistas:** quem mais tocou no seu fone, desde sempre
- **Mês a mês:** como o seu tempo ouvindo música mudou ao longo dos anos
- **Horários:** um mapa de calor com os dias e as horas em que você mais dá o play
- **Comparar:** coloca o seu histórico lado a lado com o de outra pessoa e mostra os artistas que vocês dois gostam

Feito em Python com **Pandas**, **Plotly** e **Streamlit**.

---

## Como rodar

### 1. Peça os seus dados ao Spotify

1. Entre em [spotify.com](https://www.spotify.com), vá em **Conta → Privacidade da conta**.
2. Marque **Histórico de streaming estendido** e peça os dados.
3. O Spotify manda um e-mail com um `.zip` (pode demorar alguns dias).
4. Dentro dele estão os arquivos `Streaming_History_Audio_*.json`. São esses que o app usa.

### 2. Envie a pasta no app
1. Descompacte o .zip no computador.
2. Abra o app e, na barra lateral, selecione a pasta descompactada.
3. O app usa só os arquivos Streaming_History_Audio_*.json.

### Para comparar, ative Comparar com outra pessoa e envie a pasta dela.
A pasta é enviada ao servidor onde o app está rodando para ser processada. O código não grava os arquivos em disco, e o resultado fica em memória temporária.

## Como rodar no seu computador
 
Execução local

Tenha o Python 3.10 ou superior instalado.
bash
git clone https://github.com/helenafranco20261-dev/trabalho-final.git
cd trabalho-final
python -m venv .venv

Ative o ambiente virtual conforme o sistema:
• Windows: execute .venv\Scripts\activate
• macOS ou Linux: execute source .venv/bin/activate
Depois, instale os pacotes e inicie a aplicação:
bash
pip install -r requirements.txt
streamlit run app.py
Use o código com cuidado.
Para executar a suíte de verificação, rode python -m pytest.
---
 
## Como o código está organizado
 
```
app.py               → a interface (Streamlit)
src/
├── registro.py      → uma reprodução (música ou podcast)
├── carregador.py    → lê os JSON do Spotify (de uma pasta ou do upload)
├── historico.py     → a lista de reproduções e o perfil da pessoa
├── analisador.py    → as contas (top artistas, horários, mês a mês)
└── visualizador.py  → os gráficos
tests/               → testes automáticos com pytest
```

### Decisões de orientação a objetos
 
| Arquivo | Classes | Por que assim |
|---|---|---|
| `registro.py` | `Registro` (abstrata), `RegistroMusica`, `RegistroPodcast` | **Herança:** tudo que toca tem data e duração (fica na mãe), e o que muda fica nas filhas. **Encapsulamento:** os atributos são lidos por `@property`. |
| `carregador.py` | `CarregadorSpotify`, `CarregadorUpload` | Isola a leitura do JSON. `CarregadorUpload` **herda** a conversão e só muda de onde os arquivos vêm. |
| `historico.py` | `Historico`, `Perfil` | **Composição:** um `Historico` tem vários `Registro`, e um `Perfil` tem um `Historico`. |
| `analisador.py` | `Analisador` (abstrata) e as filhas | **Polimorfismo:** o app só chama `analisar()`, e cada filha faz uma conta diferente. |
| `visualizador.py` | `Visualizador` | Separa o desenho dos gráficos das contas. |
 
### Alguns detalhes
 
- **Músicas puladas:** o que tocou menos de 30 segundos não entra na conta (é o mesmo critério do Spotify).
- **Fuso horário:** o Spotify grava tudo em UTC. O app converte para o horário de Brasília, senão quem ouve música às 22h ia aparecer ouvindo à 1h da manhã.
 
---
 
## Uso de inteligência artificial
 
Usamos inteligência artificial (Claude, da Anthropic; Gemini, da Google) como apoio neste trabalho, para escrever e ajustar partes do código, como o upload da pasta do Spotify, revisar textos e tirar dúvidas sobre a publicação do app.
 
O trabalho humano esteve em lapidar o que foi gerado: definimos o design do app, como as cores, as fontes e a organização da tela, testamos o funcionamento e humanizamos os textos e comentários para que o projeto ficasse humanizado.
 
---
 
## Aprendizados
 
**O que deu certo**
- Dividir o código em classes com uma responsabilidade cada deixou o trabalho em grupo muito mais fácil: cada uma mexia no seu arquivo sem quebrar o das outras.
- O polimorfismo dos analisadores deixou as análises padronizadas: todas respondem ao mesmo `analisar()`.
- O Streamlit permitiu fazer uma interface bonita sem precisar aprender HTML e JavaScript.
 
**O que deu errado**
- Os horários estavam errados no começo: parecia que a gente ouvia música de madrugada. Descobrimos que o Spotify grava tudo em UTC e passamos a converter para o horário de Brasília.
- Músicas puladas em poucos segundos estavam inflando os rankings. Usamos o mesmo critério do Spotify (menos de 30 segundos não conta).
- Alguns itens do histórico não têm nome nenhum (audiobooks, arquivos locais). O carregador quebrava com eles até a gente decidir ignorá-los.
- O app recarregava os dados toda vez que trocávamos de aba. Resolvemos com o cache do Streamlit (`st.cache_data`).
- Na nuvem, o app não tinha como ler pastas do computador de quem acessava. Trocamos o caminho da pasta por um botão de upload.
 
**O que a gente aprendeu**
- Orientação a objetos na prática: herança, encapsulamento, composição e polimorfismo em um projeto de verdade, e não só em exercício.
- Pandas para agrupar e somar dados (`groupby`, `pivot`, `concat`).
- Que dados reais são bagunçados, e que boa parte do trabalho é limpar e entender os dados antes de analisar.
- Git e GitHub para trabalhar em três pessoas no mesmo código, e o `.gitignore` para não publicar dados pessoais.
- Testes automáticos com `pytest`, que pegaram erros antes de chegarem ao app.
