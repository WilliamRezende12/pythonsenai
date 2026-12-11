
import customtkinter as ctk
from PIL import Image
import menu

def main():
    EMAIL = "1"
    SENHA = "1"

    def valida_login():
        email_digitado = email.get()
        senha_digitada = senha.get()

        if EMAIL == email_digitado and SENHA == senha_digitada:
            status_login.configure(
                text="Bem-vindo!",
                text_color="green",
                font=("Roboto", 18, "bold")
            )

            botao.configure(state="disabled")
            janela.after(1000, abrir_menu)
        else:
            status_login.configure(
                text="Login e/ou senha incorretos!",
                text_color="red",
                font=("Roboto", 15, "bold")
            )

    def abrir_menu():
        for elemento in janela.winfo_children():
            elemento.destroy()

        menu.main(janela)

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    janela = ctk.CTk()
    janela.geometry("400x550")
    janela.resizable(False, False)
    janela.title("Login do sistema")

    titulo = ctk.CTkLabel(
        janela,
        text="Bem vindo ao Sistema!",
        font=("Roboto", 21, "bold")
    )
    titulo.pack(pady=40)

    imagem = ctk.CTkImage(
        dark_image=Image.open("logo_login.png"),
        size=(250, 130)
    )

    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=10)

    email = ctk.CTkEntry(
        janela,
        placeholder_text="Digite seu e-mail:",
        width=300,
        height=40
    )
    email.pack(pady=10)

    senha = ctk.CTkEntry(
        janela,
        placeholder_text="Digite sua senha:",
        show="*",
        width=300,
        height=40
    )
    senha.pack(pady=10)

    botao = ctk.CTkButton(
        janela,
        text="ACESSAR",
        font=("Roboto", 15, "bold"),
        width=300,
        height=50,
        command=valida_login
    )
    botao.pack(pady=20)

    status_login = ctk.CTkLabel(janela, text="")
    status_login.pack(pady=10)

    janela.mainloop()


if __name__ == "__main__":
    main()