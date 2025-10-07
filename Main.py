""" Tou tentando fazer um jardim aqui em casa então vou fazer o trabalho sobre plantas """

from Prova import GerenciadorPlantas

def main():
    g = GerenciadorPlantas()
    
    # Adicionar plantas
    g.adicionar_planta("Rosa")
    g.adicionar_planta("Orquídea")
    g.adicionar_planta("Nephentes")

    # Regar plantas
    g.regar_planta("Rosa", 30)
    g.regar_planta("Orquídea", 100)
    g.regar_planta("Nephentes", 300)

    # Obter resutados
    print(f"Status da Rosa: {g.obter_status('Rosa')}")
    print(f"Status da Orquídea: {g.obter_status('Orquídea')}")
    print(f"Status da Nephentes: {g.obter_status('Nephentes')}")

if __name__ == "__main__":
    main()
