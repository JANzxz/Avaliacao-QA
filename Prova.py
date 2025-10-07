class Planta:
    def __init__(self, nome):
        self.nome = nome
        self.agua = 0
        self.status = "seca"

    def regar(self, ml):
        if ml < 0:
            raise ValueError("Não pode regar com quantidade negativa")
        self.agua += ml
        if self.agua < 50:
            self.status = "seca"
        elif 50 <= self.agua <= 200:
            self.status = "saudável"
        else:
            self.status = "encharcada"

class GerenciadorPlantas:
    def __init__(self):
        self.plantas = {}

    def adicionar_planta(self, nome):
        if nome in self.plantas:
            raise ValueError("Planta já existe")
        self.plantas[nome] = Planta(nome)

    def regar_planta(self, nome, ml):
        if nome not in self.plantas:
            raise ValueError("Planta não encontrada")
        self.plantas[nome].regar(ml)

    def obter_status(self, nome):
        if nome not in self.plantas:
            raise ValueError("Planta não encontrada")
        return self.plantas[nome].status