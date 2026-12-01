from mod_inputs import recebe_str
from mod_msg import msg_encerramento

def finaliza_programa():
    while True:
        try:
            opcao = recebe_str("\nDeseja finalizar o programa? Digite S para [SIM] ou N para [NÃO] e executar novamente o programa.")
            if opcao in("S", "s") or opcao in("N", "n"):
                break
            else:
                print("Opção inválida!\n")
        except:
            print("Valor inválido!")
    if opcao in("S", "s"):
        msg_encerramento()
        return False
    else:
        return True