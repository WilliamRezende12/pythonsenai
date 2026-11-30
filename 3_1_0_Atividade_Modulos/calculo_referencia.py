from math import pi
from mod_inputs import inp_float
import mod_msg
import mod_sair

def calculo_circunferencia():
    while True:
            raio = inp_float("Digite o valor do raio para calcular a circunferência: ")
            if raio <= 0:
                print("O valor do raio tem que ser positivo!")
            else:
                break
    return raio

start = True
while start:
    mod_msg.msg_inicial()
    raio = calculo_circunferencia()    
    resultado = 2 * pi * raio
    print("O raio é de: ", raio)
    print("O resultado da circunferência é de: ", round(resultado, 2))
    start = mod_sair.finalizar()