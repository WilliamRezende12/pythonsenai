def inp_str(mensagem):
    while True:
        try:
            texto = str(input(mensagem))
            break
        except:
            print("Valor inválido. Por favor digite um texto.\n")
    return texto

def inp_int(mensagem):
    while True:
        try:
            numero = int(input(mensagem))
            break
        except:
            print("Valor inválido. Por favor digite um número inteiro.\n")
    return numero

def inp_float(mensagem):
    while True:
        try:
            numero = float(input(mensagem).replace(",", "."))
            break
        except:
            print("Valor inválido. Por favor digite apenas números.\n")
    return numero