# -*- coding: utf-8 -*-
"""P-141 (25/09/2026): o executor paralelo da suite NAO entra na impressao do ambiente.

O pedido foi "pytest-xdist no grupo de desenvolvimento". O grupo `dev` e lido por
`ambiente.declarado()`, e a impressao que ele produz (7565df1381e2c1ed) esta gravada em
resultados pre-registrados. Um executor de teste nao muda numero nenhum; se mudasse a
impressao, o resultado passaria a acusar "ambiente diferente" sem que nada nele mudasse
-- um alarme falso no instrumento que existe para acusar a mudanca verdadeira."""
import os
import tomllib

import ambiente
import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)


def _pyproject():
    with open(os.path.join(RAIZ, "pyproject.toml"), "rb") as f:
        return tomllib.load(f)


def _pino_exato(grupo, nome):
    pinos = [p for p in grupo if p.startswith(f"{nome}==")]
    assert len(pinos) == 1, (nome, grupo)
    return pinos[0]


def _com_xdist_em_dev(texto):
    grupos = tomllib.loads(texto)["project"]["optional-dependencies"]
    pino_pytest = _pino_exato(grupos["dev"], "pytest")
    pino_xdist = _pino_exato(grupos["paralelo"], "pytest-xdist")
    alvo = f'"{pino_pytest}",'
    assert texto.count(alvo) == 1, "a mutacao exige uma ancora unica no manifesto"
    return texto.replace(alvo, alvo + f' "{pino_xdist}",')


def test_P141_xdist_mora_no_grupo_paralelo_com_pino_exato():
    grupo = _pyproject()["project"]["optional-dependencies"]["paralelo"]
    assert any(x.startswith("pytest-xdist==") for x in grupo), grupo
    assert all("==" in x for x in grupo), "sem pino, um pip install amanha muda o executor"


def test_P141_xdist_fora_da_impressao_do_ambiente():
    assert "pytest-xdist" not in ambiente.declarado()["versoes"], (
        "pytest-xdist entrou em dependencies/dev e mudou a impressao do ambiente. O lugar "
        "dele e o grupo `paralelo`.")


@pytest.mark.parametrize("pinos_simulados", [False, True], ids=["reais", "simulados"])
def test_P141_MUTACAO_xdist_em_dev_mudaria_a_impressao(tmp_path, pinos_simulados):
    """P-186: a mutacao independe das versoes e muda SOMENTE a presenca do xdist.

    O segundo caso troca os dois pinos numa copia, sem instalar nada. Falha com os
    literais antigos mesmo depois de restaurar pytest no manifesto real.
    """
    caminho_real = os.path.join(RAIZ, "pyproject.toml")
    with open(caminho_real, encoding="utf-8") as f:
        original = f.read()
    texto = original
    if pinos_simulados:
        grupos = tomllib.loads(texto)["project"]["optional-dependencies"]
        for grupo, nome in (("dev", "pytest"), ("paralelo", "pytest-xdist")):
            pino = _pino_exato(grupos[grupo], nome)
            simulado = f"{nome}==0.0.0"  # cenario sintetico, nunca instalado
            assert pino != simulado
            alvo = f'"{pino}"'
            assert texto.count(alvo) == 1
            texto = texto.replace(alvo, f'"{simulado}"')

    copia = tmp_path / "pyproject.toml"
    copia.write_text(texto, encoding="utf-8")
    versoes_antes = ambiente.declarado(str(copia))["versoes"]
    impressao_antes = ambiente.impressao(str(copia))
    assert "pytest-xdist" not in versoes_antes

    copia.write_text(_com_xdist_em_dev(texto), encoding="utf-8")
    grupos = tomllib.loads(copia.read_text(encoding="utf-8"))["project"]["optional-dependencies"]
    pino_xdist = _pino_exato(grupos["paralelo"], "pytest-xdist")
    assert pino_xdist in grupos["dev"]
    assert ambiente.declarado(str(copia))["versoes"] == {
        **versoes_antes, "pytest-xdist": pino_xdist.split("==", 1)[1]}
    assert ambiente.impressao(str(copia)) != impressao_antes
    with open(caminho_real, encoding="utf-8") as f:
        assert f.read() == original, "a mutacao so pode alterar a copia temporaria"
