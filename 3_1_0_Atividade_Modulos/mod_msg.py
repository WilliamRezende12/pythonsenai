import pyfiglet

def msg_inicial():
    mensagem = pyfiglet.figlet_format("Bem vindo ao Software!", font="pagga")
    print(mensagem)

def msg_calculadora():
    mensagem = pyfiglet.figlet_format("Bem vindo a Calculadora!", font="pagga")
    print(mensagem)

def msg_unimed():
    mensagem = pyfiglet.figlet_format("Cálculo de IMC UNIMED", font="pagga")
    print(mensagem)

def msg_encerramento():
    mensagem = pyfiglet.figlet_format("Programa finalizado.", font="pagga")
    print(mensagem)