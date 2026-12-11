
import customtkinter as ctk


def main(janela_principal, ao_fechar):

    # Destinos e distâncias
    destinos = {
        "Congonhas/SP - 102 KM": 102,
        "Guarulhos/SP - 112 KM": 112,
        "Campo de Marte/SP - 98 KM": 98,
        "Pinto Martins/CE - 2.922 KM": 2922,
        "Eduardo Gomes/AM - 6.294 KM": 6294
    }

    # Fatores das embalagens
    embalagens = {
        "Papelão": 0.015,
        "Container": 0.026
    }

    # Fechar janela
    def fechar_janela():
        janela.destroy()
        ao_fechar()

    # Sair do sistema
    def sair_programa():
        mensagem_saida.configure(
            text="Saindo...",
            text_color="red"
        )
        janela.update_idletasks()
        janela.after(1000, janela_principal.destroy)

    # Converter valores
    def converter_numero(campo):
        valor = campo.get().strip().replace(",", ".")
        try:
            numero = float(valor)
        except ValueError:
            raise ValueError("Digite apenas números.")

        if numero <= 0:
            raise ValueError("Digite somente valores maiores que zero!")

        return numero

    # Limpar todos os filtros
    def limpar_filtros():

        destino_var.set("Selecione o destino")
        embalagem_var.set("Selecione a embalagem")

        altura.delete(0, "end")
        largura.delete(0, "end")
        profundidade.delete(0, "end")
        peso.delete(0, "end")
        total.delete(0, "end")

        resultado_titulo.configure(text="")
        resultado_valor.configure(text="")
        mensagem.configure(text="")

    # Calcular frete
    def calcular_frete():

        # Verificar campos vazios e seleções
        campos_obrigatorios = [
            altura.get().strip(),
            largura.get().strip(),
            profundidade.get().strip(),
            peso.get().strip(),
            total.get().strip()
        ]

        if (
            any(campo == "" for campo in campos_obrigatorios)
            or destino_var.get() not in destinos
            or embalagem_var.get() not in embalagens
        ):
            resultado_titulo.configure(text="")
            resultado_valor.configure(text="")

            mensagem.configure(
                text="Erro! Preencha todas as informações para calcular o frete.",
                text_color="red",
                font=("Roboto", 13, "bold")
            )
            return

        try:
            # Receber dimensões e peso
            y = converter_numero(altura)
            x = converter_numero(largura)
            z = converter_numero(profundidade)
            w = converter_numero(peso)

            # Quantidade de itens
            quantidade = total.get().strip()

            if not quantidade.isdigit() or int(quantidade) <= 0:
                raise ValueError("Digite uma quantidade inteira válida!")

            total_itens = int(quantidade)

            # Destino e embalagem
            distancia = destinos[destino_var.get()]
            fator = embalagens[embalagem_var.get()]

            # Fórmula original
            cubagem = y * x * z * 166.67

            if cubagem >= w:
                peso_real = cubagem
            else:
                peso_real = w

            resultado = peso_real * distancia * fator * total_itens

            # Formatação em reais
            valor_formatado = (
                f"R$ {resultado:,.2f}"
                .replace(",", "X")
                .replace(".", ",")
                .replace("X", ".")
            )

            resultado_titulo.configure(
                text="O VALOR DO FRETE É DE:",
                text_color="white"
            )

            resultado_valor.configure(
                text=valor_formatado,
                text_color="#27A6F5"
            )

            mensagem.configure(text="")

        except ValueError as erro:
            resultado_titulo.configure(text="")
            resultado_valor.configure(text="")

            mensagem.configure(
                text=str(erro),
                text_color="red"
            )

        except OverflowError:
            resultado_titulo.configure(text="")
            resultado_valor.configure(text="")

            mensagem.configure(
                text="Valores muito grandes para calcular!",
                text_color="red"
            )

    # Configurações da janela
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    janela = ctk.CTkToplevel(janela_principal)
    janela.geometry("430x760")
    janela.resizable(False, False)
    janela.title("Cotação de Frete")
    janela.protocol("WM_DELETE_WINDOW", fechar_janela)

    # Título
    titulo = ctk.CTkLabel(
        janela,
        text="COTAÇÃO DE FRETE",
        font=("Roboto", 27, "bold"),
        text_color="#27A6F5"
    )
    titulo.pack(pady=(12, 5))

    subtitulo = ctk.CTkLabel(
        janela,
        text="Preencha os dados para calcular o frete.",
        font=("Roboto", 13, "bold")
    )
    subtitulo.pack(pady=(0, 8))

    # Frame principal
    frame = ctk.CTkFrame(janela)
    frame.pack(padx=20, pady=5, fill="x")

    # Destino
    ctk.CTkLabel(
        frame,
        text="DESTINO",
        font=("Roboto", 13, "bold")
    ).pack(anchor="w", padx=12, pady=(8, 3))

    destino_var = ctk.StringVar(value="Selecione o destino")

    campo_destino = ctk.CTkOptionMenu(
        frame,
        variable=destino_var,
        values=[
            "Selecione o destino",
            "Congonhas/SP - 102 KM",
            "Guarulhos/SP - 112 KM",
            "Campo de Marte/SP - 98 KM",
            "Pinto Martins/CE - 2.922 KM",
            "Eduardo Gomes/AM - 6.294 KM"
        ],
        width=350,
        height=35
    )
    campo_destino.pack(padx=12, pady=(0, 8))

    # Embalagem
    ctk.CTkLabel(
        frame,
        text="TIPO DE EMBALAGEM",
        font=("Roboto", 13, "bold")
    ).pack(anchor="w", padx=12, pady=(3, 3))

    embalagem_var = ctk.StringVar(value="Selecione a embalagem")

    campo_embalagem = ctk.CTkOptionMenu(
        frame,
        variable=embalagem_var,
        values=[
            "Selecione a embalagem",
            "Papelão",
            "Container"
        ],
        width=350,
        height=35
    )
    campo_embalagem.pack(padx=12, pady=(0, 8))

    # Dimensões
    ctk.CTkLabel(
        frame,
        text="DIMENSÕES E PESO",
        font=("Roboto", 13, "bold")
    ).pack(anchor="w", padx=12, pady=(3, 5))

    campos = ctk.CTkFrame(frame, fg_color="transparent")
    campos.pack(padx=8, fill="x")

    campos.grid_columnconfigure((0, 1), weight=1)

    # Altura
    altura_frame = ctk.CTkFrame(campos, fg_color="transparent")
    altura_frame.grid(row=0, column=0, padx=4, pady=4, sticky="ew")

    ctk.CTkLabel(
        altura_frame,
        text="Altura (MTS)",
        font=("Roboto", 12, "bold")
    ).pack(anchor="w")

    altura = ctk.CTkEntry(
        altura_frame,
        placeholder_text="Ex.: 1.50",
        height=35
    )
    altura.pack(fill="x")

    # Largura
    largura_frame = ctk.CTkFrame(campos, fg_color="transparent")
    largura_frame.grid(row=0, column=1, padx=4, pady=4, sticky="ew")

    ctk.CTkLabel(
        largura_frame,
        text="Largura (MTS)",
        font=("Roboto", 12, "bold")
    ).pack(anchor="w")

    largura = ctk.CTkEntry(
        largura_frame,
        placeholder_text="Ex.: 1.20",
        height=35
    )
    largura.pack(fill="x")

    # Profundidade
    profundidade_frame = ctk.CTkFrame(campos, fg_color="transparent")
    profundidade_frame.grid(row=1, column=0, padx=4, pady=4, sticky="ew")

    ctk.CTkLabel(
        profundidade_frame,
        text="Profundidade (MTS)",
        font=("Roboto", 12, "bold")
    ).pack(anchor="w")

    profundidade = ctk.CTkEntry(
        profundidade_frame,
        placeholder_text="Ex.: 2.00",
        height=35
    )
    profundidade.pack(fill="x")

    # Peso
    peso_frame = ctk.CTkFrame(campos, fg_color="transparent")
    peso_frame.grid(row=1, column=1, padx=4, pady=4, sticky="ew")

    ctk.CTkLabel(
        peso_frame,
        text="Peso (KG)",
        font=("Roboto", 12, "bold")
    ).pack(anchor="w")

    peso = ctk.CTkEntry(
        peso_frame,
        placeholder_text="Ex.: 500",
        height=35
    )
    peso.pack(fill="x")

    # Quantidade e limpar filtros
    ctk.CTkLabel(
        frame,
        text="QUANTIDADE DE ITENS",
        font=("Roboto", 12, "bold")
    ).pack(anchor="w", padx=12, pady=(10, 4))

    quantidade_frame = ctk.CTkFrame(
        frame,
        fg_color="transparent"
    )
    quantidade_frame.pack(padx=12, pady=(0, 12), fill="x")

    total = ctk.CTkEntry(
        quantidade_frame,
        placeholder_text="Quantidade",
        height=38,
        width=145,
        justify="center"
    )
    total.pack(side="left", padx=(0, 8))

    botao_limpar = ctk.CTkButton(
        quantidade_frame,
        text="LIMPAR FILTROS",
        font=("Roboto", 12, "bold"),
        height=38,
        command=limpar_filtros
    )
    botao_limpar.pack(side="left", fill="x", expand=True)

    # Calcular
    botao = ctk.CTkButton(
        janela,
        text="CALCULAR FRETE",
        font=("Roboto", 14, "bold"),
        width=350,
        height=42,
        hover_color="#12558A",
        command=calcular_frete
    )
    botao.pack(pady=8)

    # Resultado
    resultado_titulo = ctk.CTkLabel(
        janela,
        text="",
        font=("Roboto", 13, "bold")
    )
    resultado_titulo.pack(pady=(3, 0))

    resultado_valor = ctk.CTkLabel(
        janela,
        text="",
        font=("Roboto", 29, "bold")
    )
    resultado_valor.pack(pady=2)

    mensagem = ctk.CTkLabel(
        janela,
        text="",
        font=("Roboto", 11, "bold"),
        wraplength=380
    )
    mensagem.pack(pady=2)

    # Voltar ao menu
    botao_voltar = ctk.CTkButton(
        janela,
        text="VOLTAR AO MENU",
        font=("Roboto", 13, "bold"),
        width=350,
        height=38,
        command=fechar_janela
    )
    botao_voltar.pack(pady=(2, 1))

    # Sair do sistema
    botao_sair = ctk.CTkButton(
        janela,
        text="SAIR DO SISTEMA",
        font=("Roboto", 13, "bold"),
        width=350,
        height=38,
        fg_color="red",
        hover_color="#D62B2B",
        command=sair_programa
    )
    botao_sair.pack(pady=(2, 1))

    mensagem_saida = ctk.CTkLabel(
        janela,
        text="",
        font=("Roboto", 12, "bold")
    )
    mensagem_saida.pack(pady=1)

    return janela