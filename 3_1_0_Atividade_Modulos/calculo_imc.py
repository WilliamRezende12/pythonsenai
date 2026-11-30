import pyfiglet
import mod_inputs
import mod_sair
import mod_msg

def infos_pessoais():
        mod_msg.msg_unimed()
        nome = mod_inputs.inp_str("\nDigite seu nome: ")
        while True:
            idade = mod_inputs.inp_int("\nDigite sua idade em anos: ")
            if idade < 20:
                print("Idade inválida! Apenas permitido para maiores de 20 anos.")
            else:
                break
        while True:
            peso = mod_inputs.inp_float("\nDigite seu peso em KGS: ".replace(",", "."))
            if peso <= 0:
                print("Erro! O valor deve ser positivo.")
            else:
                break
        while True:
            altura = mod_inputs.inp_float("\nDigite sua altura em mts: ".replace(",", "."))
            if altura <= 0:
                print("Erro! O valor deve ser positivo!")
            else:
                break
        return nome, idade, peso, altura

def calculo_imc(peso, altura):
        resultado_imc = peso / (altura ** 2)
        return round(resultado_imc, 2)

def tabela_01(resultado_imc):
    if resultado_imc < 18.5:
        print("Classificação: Baixo peso.")
    elif resultado_imc > 18.5 and resultado_imc <= 24.99:
        print("Classificação: Normal.")
    elif resultado_imc > 25 and resultado_imc <= 29.99:
        print("Classificação: Sobrepeso.")
    else:
        print("Classificação: Obesidade.")

def tabela_02(resultado_imc):
    if resultado_imc < 22:
        print("Classificação: Baixo peso.")
    elif resultado_imc > 22 and resultado_imc <= 27:
        print("Classificação: Normal.")
    elif resultado_imc > 27 and resultado_imc <= 29.99:
        print("Classificação: Sobrepeso.")
    else:
        print("Classificação: Obesidade.")

def validar_tabelas(idade, resultado_imc):
    if idade >= 20 and idade <= 59:
        tabela_01(resultado_imc)
    else:
        tabela_02(resultado_imc)

start = True
while start:
    nome, idade, peso, altura = infos_pessoais()
    resultado = calculo_imc(peso, altura)
    print("\n================== DADOS INFORMADOS ==================\n")
    print("Seu nome é:", nome)
    print("Sua idade é:", idade, "anos.")
    print("Sua altura é: ", altura)
    print("Seu peso é", peso, "KG.")
    print("O resultado do seu IMC é: ", resultado)
    validar_tabelas(idade, resultado)
    start = mod_sair.finalizar()