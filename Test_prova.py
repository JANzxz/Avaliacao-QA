import pytest
from Prova import GerenciadorPlantas

def test_adicionar_planta():
    g = GerenciadorPlantas()
    g.adicionar_planta("Rosa")
    assert g.obter_status("Rosa") == "seca"
    with pytest.raises(ValueError):
        g.adicionar_planta("Rosa")

def test_regar_planta():
    g = GerenciadorPlantas()
    g.adicionar_planta("Orquídea")
    g.regar_planta("Orquídea", 30)
    assert g.obter_status("Orquídea") == "seca"
    g.regar_planta("Orquídea", 50)
    assert g.obter_status("Orquídea") == "saudável"
    g.regar_planta("Orquídea", 200)
    assert g.obter_status("Orquídea") == "encharcada"
    with pytest.raises(ValueError):
        g.regar_planta("Orquídea", -10)

def test_planta_inexistente():
    g = GerenciadorPlantas()
    with pytest.raises(ValueError):
        g.regar_planta("Cacto", 50)
    with pytest.raises(ValueError):
        g.obter_status("Cacto")
