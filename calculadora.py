while True:
    num1 = float(input("\nDigite o primeiro valor: "))
    num2 = float(input("Digite o segundo valor: "))

    print("Operações: soma, subtracao, divisao, multiplicacao (ou 'sair')")
    op = input("Digite a operação: ").lower().strip()

    if op == "sair":
        print("Encerrando a calculadora. Até logo!")
        break # Sai do laço while

    match op:
        case "soma":
            print(f"Resultado: {num1 + num2}")
        case "subtracao":
            print(f"Resultado: {num1 - num2}")
        case "divisao":
            print(f"Resultado: {num1 / num2}" if num2 != 0 else "Erro: Divisão por zero")
        case "multiplicacao":
            print(f"Resultado: {num1 * num2}")
        case _:
            print("Operação inválida!")
