
import customtkinter as ctk


def main(janela_principal, ao_fechar):

    def fechar_janela():
        janela.destroy()
        ao_fechar()

    def sair_programa():
        mensagem_saida.configure(text="Saindo...", text_color="red")
        janela.update_idletasks()
        janela.after(1000, janela_principal.destroy)

    valor_atual = ""
    primeiro_valor = None
    operacao = None
    novo_numero = False

    # Atualiza o visor
    def atualizar_visao():
        texto = valor_atual if valor_atual else "0"

        if operacao is not None and primeiro_valor is not None:
            texto = str(primeiro_valor) + " " + operacao

            if valor_atual and not novo_numero:
                texto += " " + valor_atual

        visor.configure(text=texto)

    # Digita números
    def digitar_numero(numero):
        nonlocal valor_atual, novo_numero

        if novo_numero:
            valor_atual = ""
            novo_numero = False

        if numero == ".":
            if "." not in valor_atual:
                valor_atual += "." if valor_atual else "0."
        else:
            valor_atual += numero

        atualizar_visao()

    # Seleciona operação
    def selecionar_operacao(op):
        nonlocal primeiro_valor, operacao, novo_numero

        try:
            primeiro_valor = float(valor_atual or "0")
            operacao = op
            novo_numero = True
            atualizar_visao()

        except ValueError:
            limpar()

    # Calcula resultado
    def calcular():
        nonlocal valor_atual, primeiro_valor, operacao, novo_numero

        try:
            segundo_valor = float(valor_atual or "0")

            if primeiro_valor is None or operacao is None:
                return

            if operacao == "+":
                resultado = primeiro_valor + segundo_valor

            elif operacao == "-":
                resultado = primeiro_valor - segundo_valor

            elif operacao == "X":
                resultado = primeiro_valor * segundo_valor

            elif operacao == "/":
                resultado = primeiro_valor / segundo_valor

            elif operacao == "RAIZ":
                if segundo_valor == 0:
                    raise ValueError("Índice da raiz não pode ser zero.")

                resultado = primeiro_valor ** (1 / segundo_valor)

            else:
                return

            if isinstance(resultado, complex):
                raise ValueError("Não foi possível calcular esse resultado.")

            valor_atual = str(round(resultado, 6))
            primeiro_valor = None
            operacao = None
            novo_numero = True

            mensagem.configure(text="")
            atualizar_visao()

        except ZeroDivisionError:
            mostrar_erro("Não é possível dividir por zero!")

        except ValueError as erro:
            mostrar_erro(str(erro))

        except OverflowError:
            mostrar_erro("Resultado muito grande!")

    # Limpa os valores
    def limpar():
        nonlocal valor_atual, primeiro_valor, operacao, novo_numero

        valor_atual = ""
        primeiro_valor = None
        operacao = None
        novo_numero = False

        mensagem.configure(text="")
        atualizar_visao()

    # Mostra erros
    def mostrar_erro(texto):
        nonlocal valor_atual, primeiro_valor, operacao, novo_numero

        visor.configure(text="Erro")
        mensagem.configure(text=texto, text_color="red")

        valor_atual = ""
        primeiro_valor = None
        operacao = None
        novo_numero = False

    # Configurações da janela
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    janela = ctk.CTkToplevel(janela_principal)
    janela.geometry("400x760")
    janela.resizable(False, False)
    janela.title("Calculadora")
    janela.protocol("WM_DELETE_WINDOW", fechar_janela)

    # Título
    titulo = ctk.CTkLabel(
        janela,
        text="CALCULADORA",
        font=("Roboto", 30, "bold"),
        text_color="#27A6F5"
    )
    titulo.pack(pady=(20, 15))

    # Visor
    visor = ctk.CTkLabel(
        janela,
        text="0",
        font=("Roboto", 35, "bold"),
        width=340,
        height=90,
        anchor="e",
        fg_color="#202020",
        corner_radius=10
    )
    visor.pack(padx=25, pady=10, fill="x")

    # Mensagem de erro
    mensagem = ctk.CTkLabel(
        janela,
        text="",
        font=("Roboto", 13, "bold")
    )
    mensagem.pack(pady=3)

    # Teclado
    teclado = ctk.CTkFrame(janela, fg_color="transparent")
    teclado.pack(pady=15)

    botoes = [
        ["7", "8", "9", "/"],
        ["4", "5", "6", "X"],
        ["1", "2", "3", "-"],
        ["C", "0", ".", "+"]
    ]

    for linha, botoes_linha in enumerate(botoes):
        for coluna, texto in enumerate(botoes_linha):

            if texto == "C":
                comando = limpar
                cor = "#B33A3A"

            elif texto in ["+", "-", "X", "/"]:
                comando = lambda op=texto: selecionar_operacao(op)
                cor = "#1769AA"

            else:
                comando = lambda num=texto: digitar_numero(num)
                cor = "#333333"

            botao = ctk.CTkButton(
                teclado,
                text=texto,
                font=("Roboto", 22, "bold"),
                width=75,
                height=60,
                fg_color=cor,
                hover_color="#555555",
                command=comando
            )

            botao.grid(
                row=linha,
                column=coluna,
                padx=5,
                pady=5
            )

    # Botões RAIZ e IGUAL
    botao_raiz = ctk.CTkButton(
        teclado,
        text="RAIZ",
        font=("Roboto", 20, "bold"),
        width=155,
        height=60,
        fg_color="#1769AA",
        hover_color="#555555",
        command=lambda: selecionar_operacao("RAIZ")
    )
    botao_raiz.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

    botao_igual = ctk.CTkButton(
        teclado,
        text="=",
        font=("Roboto", 22, "bold"),
        width=155,
        height=60,
        fg_color="#147D4B",
        hover_color="#0D633A",
        command=calcular
    )
    botao_igual.grid(row=4, column=2, columnspan=2, padx=5, pady=5)

    # Botões inferiores
    botoes_inferiores = ctk.CTkFrame(
        janela,
        fg_color="transparent"
    )
    botoes_inferiores.pack(pady=10)

    botao_voltar = ctk.CTkButton(
        botoes_inferiores,
        text="VOLTAR AO MENU",
        font=("Roboto", 14, "bold"),
        width=300,
        height=42,
        command=fechar_janela
    )
    botao_voltar.pack(pady=6)

    botao_sair = ctk.CTkButton(
        botoes_inferiores,
        text="SAIR DO SISTEMA",
        font=("Roboto", 14, "bold"),
        width=300,
        height=42,
        fg_color="red",
        hover_color="#D62B2B",
        command=sair_programa
    )
    botao_sair.pack(pady=6)

    mensagem_saida = ctk.CTkLabel(
        janela,
        text="",
        font=("Roboto", 13, "bold")
    )
    mensagem_saida.pack(pady=2)

    return janela