from datetime import datetime

import pytest

from src.registro import Registro, RegistroMusica, RegistroPodcast

AGORA = datetime(2024, 1, 1, 12, 0)


def test_registro_e_abstrato():
    with pytest.raises(TypeError):
        Registro(AGORA, 1000)


def test_reproducao_curta_e_pulada():
    r = RegistroMusica(AGORA, 10_000, "Artista", "Faixa", "Album")
    assert r.foi_pulada


def test_polimorfismo_resumo():
    m = RegistroMusica(AGORA, 200_000, "Artista", "Faixa", "Album")
    p = RegistroPodcast(AGORA, 200_000, "Programa", "Episodio")
    assert m.categoria() == "musica"
    assert p.categoria() == "podcast"
    assert m.resumo() != p.resumo()


def test_ms_negativo_invalido():
    with pytest.raises(ValueError):
        RegistroMusica(AGORA, -1, "A", "F", "Al")
