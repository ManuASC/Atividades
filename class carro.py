class Carro:
    def __init__(self, marca, modelo, velocidade, consumo_de_combustivel):
        self.marca = marca
        self.modelo = modelo
        self.velocidade = 0
        self.consumo_de_combustivel = consumo_de_combustivel

    def acelerar(self, valor):
          if valor > 0:
              self.velocidade += valor 
              print(f"Acelerando... velocidade atual: {self.velocidade} km/h")
          else:
               print("valor de aceleração inválido!")
          pass

    def frear(self, valor):
          if valor > 0 :
               self.velocidade = max(0, self.velocidade - valor)
               print(f"Freando... velocidade atual: {self.velocidade} km/h")
          else:
               print("Valor de frenagem inválido!")
          

class CarroAutomatico(Carro):
      def __init__(self, marca, modelo, velocidade, consumo_de_combustivel,):
            super().__init__(marca, modelo, velocidade, consumo_de_combustivel)

            self.consumo_de_combustivel *= 1.20
            self.marcha = "p"

      def trocar_marcha(self, nova_marcha):
           marchas_validas = ["p", "r", "n", "d"]

           if nova_marcha not in marchas_validas:
                print("Marcha invalida!")
                return

           if self.velocidade > 0 and nova_marcha in ["p", "r"]:
            print("Não é possível p ou r com o carro em movimento!")
            return

           
           self.marcha = nova_marcha
           print(f"Marcha alterada para: {self.marcha}")
           
carro1 = CarroAutomatico("Toyota", "Corolla", 10, 12)
           
          
print("Marca:", carro1.marca)
print("Modelo:", carro1.modelo)
print("Consumo_de_combustivel:", carro1.consumo_de_combustivel)
print("Velocidade:", carro1.velocidade)
print("Marcha:", carro1.marcha)
           
carro1.trocar_marcha("d")

carro1.acelerar(50)

carro1.frear(20)

carro1.frear(50)

carro1.trocar_marcha("p")