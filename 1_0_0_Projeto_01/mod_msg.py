import pyfiglet

def msg_inicial():
    mensagem = pyfiglet.figlet_format("Seja Bem-vindo ao sistema", font="rectangles")
    mensagem1 = pyfiglet.figlet_format("COTA-FRETE", font="small")
    print(mensagem)
    print(mensagem1)

def msg_login_ini():
    mensagem = pyfiglet.figlet_format("LOGAR NO SISTEMA", font="term")
    print(mensagem)

def msg_menu_principal():
    mensagem = pyfiglet.figlet_format("Menu Principal", font="rectangles")
    mensagem1 = pyfiglet.figlet_format("0 - SAIR", font="small")
    mensagem2 = pyfiglet.figlet_format("1 - CALCULADORA", font="small")
    mensagem3 = pyfiglet.figlet_format("2 - CALCULAR FRETE", font="small")
    print(mensagem)
    print(mensagem1)
    print(mensagem2)
    print(mensagem3)

def msg_calc_ini():
    mensagem = pyfiglet.figlet_format("Bem-vindo a Calculadora!", font="rectangles")
    print(mensagem)
    print("0 - SAIR | 1 - PROSSEGUIR")

def msg_ct_aeroporto():
    mensagem = (pyfiglet.figlet_format("Cotar Frete!", font="rectangles"))
    print(mensagem)
    print("0 - SAIR | 1 - CONGONHAS/SP | 2 - GUARULHOS/SP | 3 - CAMPO DE MARTE/SP | 4 - PINTO MARTINS/CE | 5 - EDUARDO GOMES/AM \n")

def msg_embalagem():
    mensagem = (pyfiglet.figlet_format("Escolha da Embalagem:", font="rectangles"))
    print(mensagem)
    print("1 - CAIXA PAPELÃO | 2 - CAIXA CONTAINER \n")

def msg_final_programa():
    mensagem = pyfiglet.figlet_format("Obrigado por utilizar o programa COTA-FRETE!", font="rectangles")
    mensagem1 = pyfiglet.figlet_format("Volte sempre!", font="small")
    print(mensagem)
    print(mensagem1)

def msg_frete_final(aeroporto, distancia, embalagem, valor_frete):
    mensagem = pyfiglet.figlet_format("Resultado do Frete:", font="small")
    print(mensagem)
    print("Aeroporto de Origem: Viracopos")
    print("Aeroporto de Destino: ", aeroporto)
    print("Distância: ", distancia, "KM")
    print("Tipo de Embalagem: ", embalagem)
    print("Valor Total do Frete: R$", round(valor_frete, 2))
    

def msg_encerramento():
    mensagem = pyfiglet.figlet_format("Programa finalizado.", font="rectangles")
    print(mensagem)