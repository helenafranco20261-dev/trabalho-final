from datetime import datetime, timezone

from src.historico import Historico, Perfil
from src.registro import RegistroMusica

AGORA = datetime(2024, 1, 1, 12, 0, tzinfo=timezone.utc)


def _musica(artista, minutos):
    return RegistroMusica(AGORA, int(minutos * 60_000), artista, "Faixa", "Album")


def test_sem_puladas_tira_as_curtinhas():
    historico = Historico([_musica("A", 3), _musica("B", 0.1)])
    assert len(historico.sem_puladas()) == 1


def test_numeros_do_perfil():
    perfil = Perfil("Eu", Historico([_musica("A", 3), _musica("A", 2), _musica("B", 1)]))
    numeros = perfil.numeros()
    assert numeros["Reproduções"] == 3
    assert numeros["Artistas diferentes"] == 2
    assert numeros["Artista favorito"] == "A"


def test_artistas_em_comum():
    eu = Perfil("Eu", Historico([_musica("A", 3), _musica("B", 1)]))
    amigo = Perfil("Amigo", Historico([_musica("A", 5), _musica("C", 1)]))
    em_comum = eu.artistas_em_comum(amigo)
    assert list(em_comum["artista"]) == ["A"]
