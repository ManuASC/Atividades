class Produto:
    def __init__(self, nome, preco, estoque):
        self.__nome = nome
        self.__preco = preco
        self.__estoque = 0
        self.set_estoque(estoque)
        
    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def get_estoque(self):
        return self.__estoque

    def set_preco(self, valor):
        if valor >= 0:
            self.__preco = valor
        else:
            print("Preço não pode ser negativo. Operação ignorada.")

    def set_estoque(self, valor2):
        if valor2 >= 0:
            self.__estoque = valor2
        else:
             print("Estoque não pode ser negativo. Operação ignorada.")

p = Produto("Notebook", 1000, 30)
print(p.get_nome())
print(p.get_preco())
print(p.get_estoque())