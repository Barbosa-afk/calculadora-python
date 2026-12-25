import operator

OPERACOES = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def calcular(a, op, b):
    if op not in OPERACOES:
        raise ValueError("Operação inválida. Use +, -, * ou /.")
    if op == "/" and b == 0:
        raise ValueError("Não é possível dividir por zero.")
    return OPERACOES[op](a, b)


def ler_numero(mensagem):
    while True:
        try:
            return float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Digite um número válido.")


def main():
    while True:
        a = ler_numero("Primeiro número: ")
        op = input("Operação (+, -, *, /): ").strip()
        b = ler_numero("Segundo número: ")
        try:
            print(f"Resultado: {calcular(a, op, b):g}")
        except ValueError as erro:
            print(erro)
        if input("Fazer outra conta? (s/n): ").strip().lower() != "s":
            break


if __name__ == "__main__":
    main()
