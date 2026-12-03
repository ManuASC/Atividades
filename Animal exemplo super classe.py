class Animal:
    def __init__(self, nome):
        self.__nome = nome

    def get_nome(self):
        return self.__nome

    def emitir_som(self):
        return "..."

class Cachorro(Animal):  # herda de Animal
    def __init__(self, nome, raca):
        super().__init__(nome)  # chama o __init__ da superclasse
        self.__raca = raca

    def get_raca(self):
        return self.__raca

    def emitir_som(self):  # sobrescreve o método
        return "Au au!"

dog = Cachorro("Rex", "Labrador")

print(dog.get_nome())  # Rex (herdado)
print(dog.emitir_som())  # Au au! (sobrescrito)
