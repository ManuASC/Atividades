class Produto:
    def __init__(self, nome, preco):
        self.__nome = nome
        self.__preco = preco

    def exibir(self):
        print(f"Produto: {self.get_nome()}")
        print(f"Preço: R$ {self.get_preco():.2f}")
      
class CarrinhoDeCompras():
    def __init__(self):
        self.itens = []

    def adicionar(self, produto, qtd):
        self.itens.append((produto, qtd))

    def total(self):
        return sum(p.preco * q
                   for p, q in self.itens)

    def remover(self, produto):
        self.itens = [
            (p, q) for p, q in self.itens
            if p != produto
        ]

    def exibir(self):
        super().exibir()
        print("itens adicionados com sucesso!!")

p1 = Produto("miojo", 3.0)
p2 = Produto("presunto", 5.0)

CarrinhoDeCompras = CarrinhoDeCompras()
