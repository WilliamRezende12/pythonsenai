import mod_msg
import mod_inputs
import mod_finaliza
import mod_aux

def recebe_opcao():
    while True:
        mod_msg.msg_ct_aeroporto()
        opcao = mod_inputs.recebe_int("Digite uma opção: ")
        if opcao in(0, 1, 2, 3, 4, 5):
            break
        else:
            print("Opção inválida!\n")
    return opcao

def escolhe_aeroporto(opcao):
    aeroporto = ["CONGONHAS/SP", "GUARULHOS/SP", "CAMPO DE MARTE/SP", "PINTO MARTINS/CE", "EDUARDO GOMES/AM"]
    return aeroporto[opcao-1]

def escolhe_distancia(opcao):
    distancia = [102, 112, 98, 2922, 6294]
    return distancia[opcao-1]

def recebe_embalagem():
    while True:
            mod_msg.msg_embalagem()
            opcao = mod_inputs.recebe_int("Digite uma opção de embalagem: ")
            if opcao in(0, 1, 2):
                break
            else:
                print("Opção inválida!\n")
    return opcao

def tipo_emb(tipo_embalagem):
    match tipo_embalagem:
        case 1:
            embalagem = "Caixa de Papelão"
        case 2:
            embalagem = "Caixa Container"
    return embalagem

def calcula_frete(distancia, tipo_embalagem):

    y = mod_inputs.recebe_float("Digite a altura em MTS: ")
    x = mod_inputs.recebe_float("Digite a largura em MTS: ")
    z = mod_inputs.recebe_float("Digite a profundidade em MTS: ")
    w = mod_inputs.recebe_float("Digite o peso em KG: ")
    total_itens = mod_inputs.recebe_int("Digite o total de itens: ")
    
    match tipo_embalagem:
        case 1:
            # Fator Calculo caixa de papelão
            f = 0.015
        case 2: 
            # Fator Calculo container
            f = 0.026
    
    cubagem = y * x * z * 166.67

    if cubagem >= w:
        peso_real = cubagem
    else:
        peso_real = w

    formula = peso_real * distancia * f * total_itens
    return round(formula, 2)

def main():
    start = True
    while start:
        mod_aux.limpar_tela()
        opcao = recebe_opcao()
        if opcao != 0:
            aeroporto = escolhe_aeroporto(opcao)
            distancia = escolhe_distancia(opcao)
            tipo_embalagem = recebe_embalagem()
            embalagem = tipo_emb(tipo_embalagem)
            valor_frete = calcula_frete(distancia, tipo_embalagem)
            mod_msg.msg_frete_final(aeroporto, distancia, embalagem, valor_frete)
            start = mod_finaliza.finaliza_programa()
        else:
            mod_msg.msg_encerramento()
            mod_msg.msg_menu_principal()
            break

if __name__ == "__main__":
    main()