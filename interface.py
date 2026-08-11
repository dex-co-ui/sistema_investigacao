import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from sistema_evidencias import SistemaEvidencias


# ==========================================================
# SISTEMA
# ==========================================================

sistema = SistemaEvidencias()


# ==========================================================
# JANELA PRINCIPAL
# ==========================================================

janela = tk.Tk()

janela.title("Sistema de Investigação - Evidências")
janela.geometry("1100x700")
janela.resizable(False, False)


# ==========================================================
# TÍTULO
# ==========================================================

titulo = tk.Label(
    janela,
    text="BANCO DE EVIDÊNCIAS",
    font=("Arial", 22, "bold")
)

titulo.pack(pady=15)


subtitulo = tk.Label(
    janela,
    text="Cadastre e gerencie as evidências da investigação",
    font=("Arial", 11)
)

subtitulo.pack(pady=(0, 15))


# ==========================================================
# FRAME DO FORMULÁRIO
# ==========================================================

frame_formulario = tk.LabelFrame(
    janela,
    text="Dados da Evidência",
    padx=15,
    pady=10
)

frame_formulario.pack(
    padx=20,
    pady=5,
    fill="x"
)


# ==========================================================
# ID
# ==========================================================

tk.Label(
    frame_formulario,
    text="ID:"
).grid(
    row=0,
    column=0,
    padx=5,
    pady=5,
    sticky="w"
)


entrada_id = tk.Entry(
    frame_formulario,
    width=15
)

entrada_id.grid(
    row=0,
    column=1,
    padx=5,
    pady=5,
    sticky="w"
)


# ==========================================================
# NOME
# ==========================================================

tk.Label(
    frame_formulario,
    text="Nome:"
).grid(
    row=0,
    column=2,
    padx=5,
    pady=5,
    sticky="w"
)


entrada_nome = tk.Entry(
    frame_formulario,
    width=40
)

entrada_nome.grid(
    row=0,
    column=3,
    padx=5,
    pady=5,
    sticky="w"
)


# ==========================================================
# PÁGINA
# ==========================================================

tk.Label(
    frame_formulario,
    text="Página:"
).grid(
    row=0,
    column=4,
    padx=5,
    pady=5,
    sticky="w"
)


entrada_pagina = tk.Entry(
    frame_formulario,
    width=10
)

entrada_pagina.grid(
    row=0,
    column=5,
    padx=5,
    pady=5,
    sticky="w"
)


# ==========================================================
# DESCRIÇÃO
# ==========================================================

tk.Label(
    frame_formulario,
    text="Descrição:"
).grid(
    row=1,
    column=0,
    padx=5,
    pady=5,
    sticky="nw"
)


entrada_descricao = tk.Entry(
    frame_formulario,
    width=80
)

entrada_descricao.grid(
    row=1,
    column=1,
    columnspan=5,
    padx=5,
    pady=5,
    sticky="w"
)


# ==========================================================
# OBSERVAÇÕES
# ==========================================================

tk.Label(
    frame_formulario,
    text="Observações:"
).grid(
    row=2,
    column=0,
    padx=5,
    pady=5,
    sticky="nw"
)


entrada_observacoes = tk.Entry(
    frame_formulario,
    width=80
)

entrada_observacoes.grid(
    row=2,
    column=1,
    columnspan=5,
    padx=5,
    pady=5,
    sticky="w"
)


# ==========================================================
# CONFIRMADA
# ==========================================================

confirmada = tk.BooleanVar(value=False)


check_confirmada = tk.Checkbutton(
    frame_formulario,
    text="Evidência confirmada",
    variable=confirmada
)

check_confirmada.grid(
    row=3,
    column=1,
    padx=5,
    pady=5,
    sticky="w"
)


# ==========================================================
# FRAME DOS BOTÕES
# ==========================================================

frame_botoes = tk.Frame(janela)

frame_botoes.pack(
    pady=15
)


# ==========================================================
# LIMPAR CAMPOS
# ==========================================================

def limpar_campos():

    entrada_id.delete(0, tk.END)

    entrada_nome.delete(0, tk.END)

    entrada_descricao.delete(0, tk.END)

    entrada_pagina.delete(0, tk.END)

    entrada_observacoes.delete(0, tk.END)

    confirmada.set(False)

    tabela.selection_remove(
        tabela.selection()
    )


# ==========================================================
# ATUALIZAR TABELA
# ==========================================================

def atualizar_tabela():

    # Remove todos os itens atuais da tabela

    for item in tabela.get_children():

        tabela.delete(item)

    # Busca as evidências no sistema

    evidencias = sistema.listar()

    # Adiciona cada evidência na tabela

    for evidencia in evidencias:

        tabela.insert(
            "",
            "end",
            values=(
                evidencia.id,
                evidencia.nome,
                evidencia.descricao,
                evidencia.pagina,
                "Sim" if evidencia.confirmada else "Não",
                evidencia.observacoes
            )
        )


# ==========================================================
# CADASTRAR EVIDÊNCIA
# ==========================================================

def cadastrar():

    try:

        sistema.cadastrar(
            entrada_id.get(),
            entrada_nome.get(),
            entrada_descricao.get(),
            entrada_pagina.get(),
            confirmada.get(),
            entrada_observacoes.get()
        )

        messagebox.showinfo(
            "Cadastro",
            "Evidência cadastrada com sucesso!"
        )

        limpar_campos()

        atualizar_tabela()

    except ValueError as erro:

        messagebox.showerror(
            "Erro",
            str(erro)
        )


# ==========================================================
# BUSCAR EVIDÊNCIA
# ==========================================================

def buscar():

    id_evidencia = entrada_id.get().strip()

    if id_evidencia == "":

        messagebox.showwarning(
            "Busca",
            "Digite o ID da evidência."
        )

        return

    evidencia = sistema.buscar(
        id_evidencia
    )

    if evidencia is None:

        messagebox.showwarning(
            "Busca",
            "Nenhuma evidência encontrada com esse ID."
        )

        return

    # Preenche os campos encontrados

    entrada_nome.delete(
        0,
        tk.END
    )

    entrada_nome.insert(
        0,
        evidencia.nome
    )


    entrada_descricao.delete(
        0,
        tk.END
    )

    entrada_descricao.insert(
        0,
        evidencia.descricao
    )


    entrada_pagina.delete(
        0,
        tk.END
    )

    entrada_pagina.insert(
        0,
        evidencia.pagina
    )


    entrada_observacoes.delete(
        0,
        tk.END
    )

    entrada_observacoes.insert(
        0,
        evidencia.observacoes
    )


    confirmada.set(
        evidencia.confirmada
    )


# ==========================================================
# ALTERAR EVIDÊNCIA
# ==========================================================

def alterar():

    id_evidencia = entrada_id.get().strip()

    if id_evidencia == "":

        messagebox.showwarning(
            "Alteração",
            "Digite o ID da evidência que deseja alterar."
        )

        return

    try:

        sistema.alterar(
            id_evidencia,
            entrada_nome.get(),
            entrada_descricao.get(),
            entrada_pagina.get(),
            confirmada.get(),
            entrada_observacoes.get()
        )

        messagebox.showinfo(
            "Alteração",
            "Evidência alterada com sucesso!"
        )

        limpar_campos()

        atualizar_tabela()

    except ValueError as erro:

        messagebox.showerror(
            "Erro",
            str(erro)
        )


# ==========================================================
# EXCLUIR EVIDÊNCIA
# ==========================================================

def excluir():

    id_evidencia = entrada_id.get().strip()

    if id_evidencia == "":

        messagebox.showwarning(
            "Exclusão",
            "Digite ou selecione o ID da evidência."
        )

        return


    evidencia = sistema.buscar(
        id_evidencia
    )

    if evidencia is None:

        messagebox.showwarning(
            "Exclusão",
            "Evidência não encontrada."
        )

        return


    resposta = messagebox.askyesno(
        "Confirmar exclusão",
        f"Deseja excluir a evidência:\n\n"
        f"{evidencia.nome}\n\n"
        f"ID: {evidencia.id}?"
    )


    if not resposta:

        return


    try:

        sistema.excluir(
            id_evidencia
        )

        messagebox.showinfo(
            "Exclusão",
            "Evidência excluída com sucesso!"
        )

        limpar_campos()

        atualizar_tabela()

    except ValueError as erro:

        messagebox.showerror(
            "Erro",
            str(erro)
        )


# ==========================================================
# SELECIONAR EVIDÊNCIA NA TABELA
# ==========================================================

def selecionar_evidencia(event=None):

    selecionado = tabela.selection()

    if not selecionado:

        return

    item = tabela.item(
        selecionado[0]
    )

    valores = item["values"]


    # ID

    entrada_id.delete(
        0,
        tk.END
    )

    entrada_id.insert(
        0,
        valores[0]
    )


    # Nome

    entrada_nome.delete(
        0,
        tk.END
    )

    entrada_nome.insert(
        0,
        valores[1]
    )


    # Descrição

    entrada_descricao.delete(
        0,
        tk.END
    )

    entrada_descricao.insert(
        0,
        valores[2]
    )


    # Página

    entrada_pagina.delete(
        0,
        tk.END
    )

    entrada_pagina.insert(
        0,
        valores[3]
    )


    # Confirmada

    if valores[4] == "Sim":

        confirmada.set(True)

    else:

        confirmada.set(False)


    # Observações

    entrada_observacoes.delete(
        0,
        tk.END
    )

    entrada_observacoes.insert(
        0,
        valores[5]
    )


# ==========================================================
# BOTÃO CADASTRAR
# ==========================================================

botao_cadastrar = tk.Button(
    frame_botoes,
    text="Cadastrar",
    width=15,
    command=cadastrar
)

botao_cadastrar.grid(
    row=0,
    column=0,
    padx=5
)


# ==========================================================
# BOTÃO BUSCAR
# ==========================================================

botao_buscar = tk.Button(
    frame_botoes,
    text="Buscar",
    width=15,
    command=buscar
)

botao_buscar.grid(
    row=0,
    column=1,
    padx=5
)


# ==========================================================
# BOTÃO ALTERAR
# ==========================================================

botao_alterar = tk.Button(
    frame_botoes,
    text="Alterar",
    width=15,
    command=alterar
)

botao_alterar.grid(
    row=0,
    column=2,
    padx=5
)


# ==========================================================
# BOTÃO EXCLUIR
# ==========================================================

botao_excluir = tk.Button(
    frame_botoes,
    text="Excluir",
    width=15,
    command=excluir
)

botao_excluir.grid(
    row=0,
    column=3,
    padx=5
)


# ==========================================================
# BOTÃO LIMPAR
# ==========================================================

botao_limpar = tk.Button(
    frame_botoes,
    text="Limpar",
    width=15,
    command=limpar_campos
)

botao_limpar.grid(
    row=0,
    column=4,
    padx=5
)


# ==========================================================
# TABELA
# ==========================================================

frame_tabela = tk.LabelFrame(
    janela,
    text="Evidências cadastradas",
    padx=10,
    pady=10
)

frame_tabela.pack(
    padx=20,
    pady=5,
    fill="both",
    expand=True
)


# ==========================================================
# COLUNAS
# ==========================================================

colunas = (
    "id",
    "nome",
    "descricao",
    "pagina",
    "confirmada",
    "observacoes"
)


tabela = ttk.Treeview(
    frame_tabela,
    columns=colunas,
    show="headings",
    height=14
)


# ==========================================================
# CABEÇALHOS
# ==========================================================

tabela.heading(
    "id",
    text="ID"
)

tabela.heading(
    "nome",
    text="Nome"
)

tabela.heading(
    "descricao",
    text="Descrição"
)

tabela.heading(
    "pagina",
    text="Página"
)

tabela.heading(
    "confirmada",
    text="Confirmada"
)

tabela.heading(
    "observacoes",
    text="Observações"
)


# ==========================================================
# TAMANHO DAS COLUNAS
# ==========================================================

tabela.column(
    "id",
    width=60,
    anchor="center"
)

tabela.column(
    "nome",
    width=180
)

tabela.column(
    "descricao",
    width=330
)

tabela.column(
    "pagina",
    width=70,
    anchor="center"
)

tabela.column(
    "confirmada",
    width=100,
    anchor="center"
)

tabela.column(
    "observacoes",
    width=280
)


# ==========================================================
# SCROLLBAR VERTICAL
# ==========================================================

scrollbar_vertical = ttk.Scrollbar(
    frame_tabela,
    orient="vertical",
    command=tabela.yview
)


scrollbar_vertical.pack(
    side="right",
    fill="y"
)


# ==========================================================
# SCROLLBAR HORIZONTAL
# ==========================================================

scrollbar_horizontal = ttk.Scrollbar(
    frame_tabela,
    orient="horizontal",
    command=tabela.xview
)


scrollbar_horizontal.pack(
    side="bottom",
    fill="x"
)


# ==========================================================
# CONFIGURAÇÃO DAS SCROLLBARS
# ==========================================================

tabela.configure(
    yscrollcommand=scrollbar_vertical.set,
    xscrollcommand=scrollbar_horizontal.set
)


tabela.pack(
    side="left",
    fill="both",
    expand=True
)


# ==========================================================
# QUANDO CLICAR EM UMA EVIDÊNCIA
# ==========================================================

tabela.bind(
    "<<TreeviewSelect>>",
    selecionar_evidencia
)


# ==========================================================
# CARREGAR EVIDÊNCIAS EXISTENTES
# ==========================================================

atualizar_tabela()


# ==========================================================
# INICIAR PROGRAMA
# ==========================================================

janela.mainloop()