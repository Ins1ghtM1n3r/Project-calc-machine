class Maquina:

    def soma(self, a, b):
        return a + b

    def subtracao(self, a, b):
        return a - b

    def multiplicacao(self, a, b):
        return a * b

    def divisao(self, a, b):
        if b == 0:
            return "Erro: divisão por zero"
        return a / b

    def calcular(self, operacao, a, b):
        match operacao:
            case "1":
                return self.soma(a, b)
            case "2":
                return self.subtracao(a, b)
            case "3":
                return self.multiplicacao(a, b)
            case "4":
                return self.divisao(a, b)
            case _:
                return "Erro: operação inválida"


if __name__ == "__main__":
    maquina = Maquina()

    print("Escolha a operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    opcao = input("Opção: ")
    a = float(input("Primeiro número: "))
    b = float(input("Segundo número: "))

    resultado = maquina.calcular(opcao, a, b)
    print(f"Resultado: {resultado}")