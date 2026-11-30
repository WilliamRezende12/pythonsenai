import pyfiglet
import mod_inputs
import mod_sair
import mod_msg

def valida_operador():
    while True:
        print("Digite * para MULTIPLICAÇÃO")
        print("Digite / para DIVISÃO")
        print("Digite + para ADIÇÃO")
        print("Digite - para SUBTRAÇÃO\n")
        operador = mod_inputs.inp_str("Digite um operador: ")
        if operador in("*", "/", "+", "-"):
            break
        else:
            print("\nOperador inválido!\n")
    return operador

def realiza_calculo(num1, num2, operador):
    match operador:
        case "*":
            resultado = num1 * num2  
        case "/":
            resultado = num1 / num2
        case "+":
            resultado = num1 + num2
        case "-":
            resultado = num1 - num2
    return resultado

start = True
while start:
    mod_msg.msg_calculadora()
    num1 = mod_inputs.inp_float("Digite o primeiro número: ")
    num2 = mod_inputs.inp_float("Digite o segundo número: ")
    operador = valida_operador()
    resultado = realiza_calculo(num1, num2, operador)
    print(f"O resultado de {num1} {operador} {num2} é = {resultado}")
    start = mod_sair.finalizar()