import time


while True:
    try:
        operacao = input("Escolha uma operação (+ - * /) ou 'sair': ").lower()
        
        if operacao == 'sair':
            print("Saindo do programa...")
            time.sleep(0.5)
            print("programa finalizado.")
            break

        num1 = float(input("Coloque um número: "))
        num2 = float(input("Coloque outro número: ")) 

        if operacao == "+":
            result = num1 + num2
            print(f"Resultado: {round(result, 2)}")
        elif operacao == "-":
            result = num1 - num2
            print(f"Resultado: {round(result, 2)}")
        elif operacao == "*":
            result = num1 * num2
            print(f"Resultado: {round(result, 2)}")
        elif operacao == "/":
            if num2 == 0:
                print("Erro: Não é possível dividir por zero!")
            else:
                result = num1 / num2
                print(f"Resultado: {round(result, 2)}")
        else:
            print(f"'{operacao}' não é uma operação válida...")
            
    except ValueError:
        print("Erro: Por favor, digite apenas números válidos.")