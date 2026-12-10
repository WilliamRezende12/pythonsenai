import customtkinter as ctk
import calculadora

def main():
    ctk.set_appearance_mode("dark")

    ctk.set_default_color_theme("blue")

    janela = ctk.CTk()

    janela.geometry("400x550") # 400 = Largura e 550 = Altura
    janela.resizable(False, False)

    janela.title("Menu do sistema")

    titulo = ctk.CTkLabel(janela, text="COTA-FRETE", font=("Roboto", 25, "bold"), text_color="#27A6F5")
    titulo.pack(pady=40)

    subtitulo = ctk.CTkLabel(janela, text="MENU PRINCIPAL", font=("Roboto", 20, "bold"))
    subtitulo.pack(pady=20)

    botao_cota_frete = ctk.CTkButton(janela, text="COTAÇÃO DE FRETE", font=("Roboto", 15, "bold"), width=300, height=50)
    botao_cota_frete.pack(pady=20)

    botao_calculadora = ctk.CTkButton(janela, text="CALCULADORA", font=("Roboto", 15, "bold"), width=300, height=50)
    botao_calculadora.pack(pady=20)

    botao_sair = ctk.CTkButton(janela, text="SAIR", font=("Roboto", 15, "bold"), width=300, height=50, fg_color="red", hover_color="#D62B2B", command=lambda:fechar_janela(janela))
    botao_sair.pack(pady=20)

    janela.mainloop()

def fechar_janela(janela):
    janela.destroy()

def abre_calculadora():
    calculadora.main()