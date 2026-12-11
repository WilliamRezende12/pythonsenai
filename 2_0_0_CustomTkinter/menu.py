
import customtkinter as ctk
import calculadora
import cotacao_frete


def main(janela):

    janelas = {
        "calculadora": False,
        "cotacao": False
    }

    janela.title("Menu do sistema")

    def sair_programa():
        mensagem.configure(
        text="Saindo...",
        text_color="red"
        )
        janela.update_idletasks()
        janela.after(1000, janela.destroy)

    def abre_janela(nome, modulo):
        # Verifica se o módulo já está aberto
        if janelas[nome] == True:
            mensagem.configure(
                text="Módulo já aberto!",
                text_color="orange"
            )
            return

        # Bloqueia uma nova abertura
        janelas[nome] = True
        if nome == "calculadora":
            mensagem.configure(text="Abrindo calculadora...")
        else:
            mensagem.configure(text="Abrindo cotação...")
        janela.update_idletasks()

        def libera_janela():
            janelas[nome] = False
            mensagem.configure(text="")
        try:
            modulo.main(janela, libera_janela)
            # Limpa a mensagem após abrir o módulo.
            mensagem.configure(text="")
        except Exception:
            janelas[nome] = False
            raise

    titulo = ctk.CTkLabel(
        janela,
        text="COTA-FRETE",
        font=("Roboto", 25, "bold"),
        text_color="#27A6F5"
    )
    titulo.pack(pady=40)

    subtitulo = ctk.CTkLabel(
        janela,
        text="MENU PRINCIPAL",
        font=("Roboto", 20, "bold")
    )
    subtitulo.pack(pady=20)

    botao_cota_frete = ctk.CTkButton(
        janela,
        text="COTAÇÃO DE FRETE",
        font=("Roboto", 15, "bold"),
        width=300,
        height=50,
        command=lambda: abre_janela("cotacao", cotacao_frete)
    )
    botao_cota_frete.pack(pady=15)

    botao_calculadora = ctk.CTkButton(
            janela,
            text="CALCULADORA",
            font=("Roboto", 15, "bold"),
            width=300,
            height=50,
            command=lambda: abre_janela("calculadora", calculadora)
        )
    botao_calculadora.pack(pady=15)

    botao_sair = ctk.CTkButton(
        janela,
        text="SAIR",
        font=("Roboto", 15, "bold"),
        width=300,
        height=50,
        fg_color="red",
        hover_color="#D62B2B",
        command=sair_programa
    )
    botao_sair.pack(pady=15)

    mensagem = ctk.CTkLabel(
        janela,
        text="",
        font=("Roboto", 14, "bold"),
        text_color="#27A6F5"
    )
    mensagem.pack(pady=10)