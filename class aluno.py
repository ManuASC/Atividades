class Aluno: 
    def __init__(self, nome, idade, peso_kg, mensalidade):
        self.__nome = ""
        self.__idade = 0
        self.__peso_kg = 0.0
        self.__mensalidade = 0.0
        self.set_nome(nome)
        self.set_idade(idade)
        self.set_peso_kg(peso_kg)
        self.set_mensalidade(mensalidade) 

    def get_nome(self):
        return self.__nome

    def get_idade(self):
        return self.__idade

    def get_peso_kg(self):
        return self.__peso_kg

    def get_mensalidade(self):
        return self.__mensalidade

    def set_nome(self, nome):
        if len(nome) >= 3 and len(nome) <= 80:
            self.__nome = nome
        else:
            print("Nome fora do escopo, Operação cancelada")

    def set_idade(self, idade):
        if idade > 14 and idade <= 80:
            self.__idade = idade
        else:
            print("Idade inválida")

    def set_peso_kg(self, peso_kg):
        if peso_kg > 0:
            self.__peso_kg = peso_kg
        else:
            print("Peso inválido")

    def set_mensalidade(self, mensalidade):
        if mensalidade > 0:
         self.__mensalidade = mensalidade
        else:
            print("Valor inválido")

    def exibir(self):
        print(f"Nome: {self.get_nome()}")
        print(f"Idade: {self.get_idade()}")
        print(f"Peso: {self.get_peso_kg()}")
        print(f"Mensalidade: {self.get_mensalidade()}")
        print("-" * 40)

alunos =[]

while True:
    print("*** Sistema de Alunos ***")
    print("1 - Cadastrar aluno")
    print("2 - Ver aluno cadastrado")
    print("3 - Sair")

    opcao = input("\nEscolha a opção: ")

    if opcao == "1":
        nome = input("Digite o nome do aluno: ")
        idade = int(input("Digite a idade do aluno: "))
        peso_kg = float(input("Digite o kg do aluno: "))
        mensalidade = float(input("Digite a mensalidade do aluno: "))
        aluno = Aluno(nome, idade, peso_kg, mensalidade)
        alunos.append(aluno)
        print(f"Aluno {nome} cadastrado!")
        print("")

    elif opcao == "2":
        print("")
        print("*** Aluno cadastrado ***")
        print("")
        if len (alunos) > 0:
            for aluno in alunos:
             aluno.exibir()

    elif opcao == "3":
        print("Finalizando o programa...")
        break

    else:
        print("Opção inválida!")
        print("")