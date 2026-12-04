import customtkinter as ctk

NUMERO1 = "20"
NUMERO2 = "20"
OPERADOR = "+"

def valida_calculo():
    num1_digitado = num1.get()
    num2_digitado = num2.get()
    operador_digitado = operador.get()
    if NUMERO1 == num1_digitado and NUMERO2 == num2_digitado and OPERADOR == operador_digitado:
        resultado_calculo.configure(text="O resultado do cálculo é: ", text_color="green", font=("Roboto", 15, "bold"))
    else:
        resultado_calculo.configure(text="Não foi possível realizar o cálculo!", text_color="red", font=("Roboto", 15, "bold"))

ctk.set_appearance_mode("dark")

ctk.set_default_color_theme("blue")

janela = ctk.CTk()

janela.geometry("400x550") # 400 = Largura e 550 = Altura
janela.resizable(False, False)

janela.title("Calculadora do sistema")

titulo = ctk.CTkLabel(janela, text="CALCULADORA", font=("Roboto", 25, "bold"), text_color="#27A6F5")
titulo.pack(pady=40)

num1 = ctk.CTkEntry(janela, placeholder_text="Digite o primeiro número:", width=300, height=40)
num1.pack(pady=10)

num2 = ctk.CTkEntry(janela, placeholder_text="Digite o segundo número:", width=300, height=40)
num2.pack(pady=10)

operador = ctk.CTkEntry(janela, placeholder_text="Digite o operador:", width=300, height=40)
operador.pack(pady=10)

botao_calcular = ctk.CTkButton(janela, text="CALCULAR", font=("Roboto", 15, "bold"), width=300, height=50, fg_color="#709BB5", hover_color="#14425E", command=valida_calculo)
botao_calcular.pack(pady=20)

resultado_calculo = ctk.CTkLabel(janela, text="")
resultado_calculo.pack(pady=10)

janela.mainloop()