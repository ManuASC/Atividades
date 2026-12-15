class Conta:
   def __init__(self, titular, saldo):
       self.__titular = ""
       self.__saldo = 0.0
       self.set_titular(titular)
       self.set_saldo(saldo)


   def get_titular(self):
       return self.__titular

   def get_saldo(self):
       return self.__saldo

   def depositar(self, valor):
       if valor > 0:
           self.__saldo += valor
           print(f"Depósito de R${valor} realizado com sucesso!")
       else:
           print("valor de depósito inválido!")

   def set_titular(self, nome):
       if nome != "":
           self.__titular = nome
       else:
           print("nome inválido!")

   def set_saldo(self, valor):
       if valor >= 0:
           self.__saldo = valor
       else:
           print("Saldo não pode ser negativo!")
    
   def extrato(self):
       print(f"Titular da conta: {self.get_titular()}")
       print(f"Saldo da conta: {self.get_saldo()}")

class ContaCorrente(Conta):
    def __init__(self, titular, saldo, limite):
        super().__init__(titular, saldo)
        self.__limite = 0.0  
        self.set_limite(limite) 

    def get_limite(self):
        return self.__limite
    
    def set_limite(self,valor):
        if valor >= 0:
            self.__limite = valor
        else:
            print("Saldo não pode ser negativo. Operação ignorada.")

    def sacar(self, valor):
        if valor > 0 and valor <= self.get_saldo() + self.get_limite():
            novo_saldo = self.get_saldo() - valor
            self.set_saldo(novo_saldo)
            print("Saque realizado com sucesso!")
        else:
            print("saldo e limite insuficientes!")

    def extrato(self):
        super().extrato()
        print(f"O limite da conta é : {self.get_limite()}")

class ContaPoupanca(Conta):
    def __init__(self, titular, saldo, taxa_rendimento):
        super().__init__(titular, saldo) 
        self.__taxa_rendimento = 0.0
        self.set_taxa_rendimento(taxa_rendimento)

    def get_taxa_rendimento(self):
        return self.__taxa_rendimento

    def set_taxa_rendimento(self, taxa):
        if 0.1 <= taxa <= 5.0:
            self.__taxa_rendimento = taxa
        else:
            print("Taxa de rendimento invalida")

    def render(self):
        rendimento = self.get_saldo() * (self.__taxa_rendimento / 100)
        self.set_saldo(self.get_saldo() + rendimento)
        print("rendimento aplicado com sucesso!")

    def extrato(self):
        super().extrato()
        print(f"Taxa de rendimento: {self.__taxa_rendimento}%")
       
c1 = ContaCorrente("Manu", 4000, 400)
c2 = ContaPoupanca("Emanuela", 6000, 600)

print("\n ==== CONTA CORRENTE ====")

c1.extrato()
c1.depositar(300)
c1.sacar(100)
c1.extrato()

print("\n ===== CONTA POUPANÇA ====")

c2.extrato()
c2.render()
c2.extrato()