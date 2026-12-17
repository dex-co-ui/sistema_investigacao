import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from sistema_evidencias import SistemaEvidencias

sistema = SistemaEvidencias()


# ==========================================================
# FUNÇÃO AUXILIAR
# ==========================================================

def preencher(entrada, texto):

    entrada.delete(0, tk.END)

    entrada.insert(0, texto)


def criar_tabela(pai, colunas, altura):

    """
    Cria uma tabela (Treeview) com scrollbars.
    colunas = lista de (chave, titulo, largura, alinhamento)
    """

    tabela = ttk.Treeview(
        pai,
        columns=[coluna[0] for coluna in colunas],
        show="headings",
        height=altura
    )

    for chave, titulo_coluna, largura, alinhamento in colunas:

        tabela.heading(chave, text=titulo_coluna)

        tabela.column(
            chave,
            width=largura,
            anchor=alinhamento
        )

    scroll_v = ttk.Scrollbar(
        pai,
        orient="vertical",
        command=tabela.yview
    )

    scroll_h = ttk.Scrollbar(
        pai,
        orient="horizontal",
        command=tabela.xview
    )

    tabela.configure(
        yscrollcommand=scroll_v.set,
        xscrollcommand=scroll_h.set
    )

    scroll_v.pack(side="right", fill="y")
    scroll_h.pack(side="bottom", fill="x")

    tabela.pack(side="left", fill="both", expand=True)

    return tabela


# ==========================================================
# JANELA PRINCIPAL
# ==========================================================

janela = tk.Tk()

janela.title("Sistema de Investigação")
janela.geometry("1150x800")
janela.resizable(False, False)


tk.Label(
    janela,
    text="SISTEMA DE INVESTIGAÇÃO",
    font=("Arial", 22, "bold")
).pack(pady=(15, 5))

tk.Label(
    janela,
    text="Cadastre evidências e suspeitos. "
         "Quem tiver mais evidências confirmadas lidera a investigação.",
    font=("Arial", 11)
).pack(pady=(0, 10))


abas = ttk.Notebook(janela)

abas.pack(
    padx=10,
    pady=5,
    fill="both",
    expand=True
)

aba_evidencias = tk.Frame(abas)
aba_suspeitos = tk.Frame(abas)
aba_resultado = tk.Frame(abas)

abas.add(aba_evidencias, text="  Evidências  ")
abas.add(aba_suspeitos, text="  Suspeitos  ")
abas.add(aba_resultado, text="  Resultado da Investigação  ")


# ==========================================================
# ==========================================================
#  ABA 1 - EVIDÊNCIAS
# ==========================================================
# ==========================================================

frame_formulario = tk.LabelFrame(
    aba_evidencias,
    text="Dados da Evidência",
    padx=15,
    pady=10
)

frame_formulario.pack(padx=20, pady=5, fill="x")


# ID
tk.Label(frame_formulario, text="ID:").grid(
    row=0, column=0, padx=5, pady=5, sticky="w"
)

entrada_id = tk.Entry(frame_formulario, width=15)

entrada_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")


# NOME
tk.Label(frame_formulario, text="Nome:").grid(
    row=0, column=2, padx=5, pady=5, sticky="w"
)

entrada_nome = tk.Entry(frame_formulario, width=40)

entrada_nome.grid(row=0, column=3, padx=5, pady=5, sticky="w")


# PÁGINA
tk.Label(frame_formulario, text="Página:").grid(
    row=0, column=4, padx=5, pady=5, sticky="w"
)

entrada_pagina = tk.Entry(frame_formulario, width=10)

entrada_pagina.grid(row=0, column=5, padx=5, pady=5, sticky="w")


# DESCRIÇÃO
tk.Label(frame_formulario, text="Descrição:").grid(
    row=1, column=0, padx=5, pady=5, sticky="nw"
)

entrada_descricao = tk.Entry(frame_formulario, width=80)

entrada_descricao.grid(
    row=1, column=1, columnspan=5, padx=5, pady=5, sticky="w"
)


# OBSERVAÇÕES
tk.Label(frame_formulario, text="Observações:").grid(
    row=2, column=0, padx=5, pady=5, sticky="nw"
)

entrada_observacoes = tk.Entry(frame_formulario, width=80)

entrada_observacoes.grid(
    row=2, column=1, columnspan=5, padx=5, pady=5, sticky="w"
)


# SUSPEITOS ENVOLVIDOS
tk.Label(frame_formulario, text="Suspeitos\nenvolvidos:").grid(
    row=3, column=0, padx=5, pady=5, sticky="nw"
)

lista_suspeitos = tk.Listbox(
    frame_formulario,
    selectmode=tk.MULTIPLE,
    exportselection=False,
    height=4,
    width=50
)

lista_suspeitos.grid(
    row=3, column=1, columnspan=3, padx=5, pady=5, sticky="w"
)

tk.Label(
    frame_formulario,
    text="Clique no nome para\nmarcar ou desmarcar.",
    justify="left",
    fg="gray30"
).grid(row=3, column=4, columnspan=2, padx=5, pady=5, sticky="w")


# CONFIRMADA
confirmada = tk.BooleanVar(value=False)

tk.Checkbutton(
    frame_formulario,
    text="Evidência confirmada (só evidências confirmadas pontuam)",
    variable=confirmada
).grid(
    row=4, column=1, columnspan=3, padx=5, pady=5, sticky="w"
)


frame_botoes = tk.Frame(aba_evidencias)

frame_botoes.pack(pady=10)


# ----------------------------------------------------------
# LISTA DE SUSPEITOS (dentro do formulário de evidência)
# ----------------------------------------------------------

ids_lista_suspeitos = []


def suspeitos_selecionados():

    return [
        ids_lista_suspeitos[posicao]
        for posicao in lista_suspeitos.curselection()
    ]


def marcar_suspeitos(ids):

    ids_minusculos = {str(i).lower() for i in ids}

    lista_suspeitos.selection_clear(0, tk.END)

    for posicao, id_suspeito in enumerate(ids_lista_suspeitos):

        if id_suspeito.lower() in ids_minusculos:

            lista_suspeitos.selection_set(posicao)


def atualizar_lista_suspeitos():

    # Guarda o que estava marcado para não perder ao atualizar

    marcados = suspeitos_selecionados()

    lista_suspeitos.delete(0, tk.END)

    ids_lista_suspeitos.clear()

    for suspeito in sistema.listar_suspeitos():

        lista_suspeitos.insert(
            tk.END,
            f"{suspeito.id} - {suspeito.nome}"
        )

        ids_lista_suspeitos.append(suspeito.id)

    marcar_suspeitos(marcados)


def texto_suspeitos(evidencia):

    nomes = []

    for id_suspeito in evidencia.suspeitos:

        suspeito = sistema.buscar_suspeito(id_suspeito)

        nomes.append(
            suspeito.nome if suspeito else id_suspeito
        )

    return ", ".join(nomes)


# ----------------------------------------------------------
# FORMULÁRIO DE EVIDÊNCIA
# ----------------------------------------------------------

def limpar_campos():

    entrada_id.delete(0, tk.END)
    entrada_nome.delete(0, tk.END)
    entrada_descricao.delete(0, tk.END)
    entrada_pagina.delete(0, tk.END)
    entrada_observacoes.delete(0, tk.END)

    confirmada.set(False)

    lista_suspeitos.selection_clear(0, tk.END)

    tabela.selection_remove(tabela.selection())


def preencher_formulario(evidencia):

    preencher(entrada_id, evidencia.id)
    preencher(entrada_nome, evidencia.nome)
    preencher(entrada_descricao, evidencia.descricao)
    preencher(entrada_pagina, evidencia.pagina)
    preencher(entrada_observacoes, evidencia.observacoes)

    confirmada.set(evidencia.confirmada)

    marcar_suspeitos(evidencia.suspeitos)


def atualizar_tabela():

    for item in tabela.get_children():

        tabela.delete(item)

    for evidencia in sistema.listar():

        # iid = ID da evidência: assim a seleção devolve o ID
        # exatamente como foi digitado (ex.: "01" continua "01").

        tabela.insert(
            "",
            "end",
            iid=evidencia.id,
            values=(
                evidencia.id,
                evidencia.nome,
                evidencia.descricao,
                evidencia.pagina,
                "Sim" if evidencia.confirmada else "Não",
                texto_suspeitos(evidencia),
                evidencia.observacoes
            )
        )


# ----------------------------------------------------------
# AÇÕES DA EVIDÊNCIA
# ----------------------------------------------------------

def cadastrar():

    try:

        sistema.cadastrar(
            entrada_id.get(),
            entrada_nome.get(),
            entrada_descricao.get(),
            entrada_pagina.get(),
            confirmada.get(),
            entrada_observacoes.get(),
            suspeitos_selecionados()
        )

        messagebox.showinfo(
            "Cadastro",
            "Evidência cadastrada com sucesso!"
        )

        limpar_campos()

        atualizar_tudo()

    except ValueError as erro:

        messagebox.showerror("Erro", str(erro))


def buscar():

    id_evidencia = entrada_id.get().strip()

    if id_evidencia == "":

        messagebox.showwarning(
            "Busca",
            "Digite o ID da evidência."
        )

        return

    evidencia = sistema.buscar(id_evidencia)

    if evidencia is None:

        messagebox.showwarning(
            "Busca",
            "Nenhuma evidência encontrada com esse ID."
        )

        return

    preencher_formulario(evidencia)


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
            entrada_observacoes.get(),
            suspeitos_selecionados()
        )

        messagebox.showinfo(
            "Alteração",
            "Evidência alterada com sucesso!"
        )

        limpar_campos()

        atualizar_tudo()

    except ValueError as erro:

        messagebox.showerror("Erro", str(erro))


def excluir():

    id_evidencia = entrada_id.get().strip()

    if id_evidencia == "":

        messagebox.showwarning(
            "Exclusão",
            "Digite ou selecione o ID da evidência."
        )

        return

    evidencia = sistema.buscar(id_evidencia)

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

        sistema.excluir(id_evidencia)

        messagebox.showinfo(
            "Exclusão",
            "Evidência excluída com sucesso!"
        )

        limpar_campos()

        atualizar_tudo()

    except ValueError as erro:

        messagebox.showerror("Erro", str(erro))


def selecionar_evidencia(event=None):

    selecionado = tabela.selection()

    if not selecionado:

        return

    evidencia = sistema.buscar(selecionado[0])

    if evidencia is not None:

        preencher_formulario(evidencia)


# ----------------------------------------------------------
# BOTÕES
# ----------------------------------------------------------

botoes_evidencia = [
    ("Cadastrar", cadastrar),
    ("Buscar", buscar),
    ("Alterar", alterar),
    ("Excluir", excluir),
    ("Limpar", limpar_campos),
]

for coluna, (texto, comando) in enumerate(botoes_evidencia):

    tk.Button(
        frame_botoes,
        text=texto,
        width=15,
        command=comando
    ).grid(row=0, column=coluna, padx=5)


# ----------------------------------------------------------
# TABELA DE EVIDÊNCIAS
# ----------------------------------------------------------

frame_tabela = tk.LabelFrame(
    aba_evidencias,
    text="Evidências cadastradas",
    padx=10,
    pady=10
)

frame_tabela.pack(padx=20, pady=5, fill="both", expand=True)

tabela = criar_tabela(
    frame_tabela,
    [
        ("id", "ID", 60, "center"),
        ("nome", "Nome", 160, "w"),
        ("descricao", "Descrição", 260, "w"),
        ("pagina", "Página", 60, "center"),
        ("confirmada", "Confirmada", 90, "center"),
        ("suspeitos", "Suspeitos envolvidos", 190, "w"),
        ("observacoes", "Observações", 220, "w"),
    ],
    altura=10
)

tabela.bind("<<TreeviewSelect>>", selecionar_evidencia)


# ==========================================================
# ==========================================================
#  ABA 2 - SUSPEITOS
# ==========================================================
# ==========================================================

frame_form_suspeito = tk.LabelFrame(
    aba_suspeitos,
    text="Dados do Suspeito",
    padx=15,
    pady=10
)

frame_form_suspeito.pack(padx=20, pady=5, fill="x")


# ID
tk.Label(frame_form_suspeito, text="ID:").grid(
    row=0, column=0, padx=5, pady=5, sticky="w"
)

entrada_susp_id = tk.Entry(frame_form_suspeito, width=15)

entrada_susp_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")


# NOME
tk.Label(frame_form_suspeito, text="Nome:").grid(
    row=0, column=2, padx=5, pady=5, sticky="w"
)

entrada_susp_nome = tk.Entry(frame_form_suspeito, width=50)

entrada_susp_nome.grid(row=0, column=3, padx=5, pady=5, sticky="w")


# DESCRIÇÃO
tk.Label(frame_form_suspeito, text="Descrição:").grid(
    row=1, column=0, padx=5, pady=5, sticky="nw"
)

entrada_susp_descricao = tk.Entry(frame_form_suspeito, width=90)

entrada_susp_descricao.grid(
    row=1, column=1, columnspan=3, padx=5, pady=5, sticky="w"
)


# OBSERVAÇÕES
tk.Label(frame_form_suspeito, text="Observações:").grid(
    row=2, column=0, padx=5, pady=5, sticky="nw"
)

entrada_susp_observacoes = tk.Entry(frame_form_suspeito, width=90)

entrada_susp_observacoes.grid(
    row=2, column=1, columnspan=3, padx=5, pady=5, sticky="w"
)


# ÁLIBI FORTE
alibi_forte = tk.BooleanVar(value=False)

tk.Checkbutton(
    frame_form_suspeito,
    text="Álibi forte (descarta o suspeito da conclusão)",
    variable=alibi_forte
).grid(row=3, column=1, columnspan=3, padx=5, pady=5, sticky="w")


frame_botoes_suspeito = tk.Frame(aba_suspeitos)

frame_botoes_suspeito.pack(pady=10)


def limpar_campos_suspeito():

    entrada_susp_id.delete(0, tk.END)
    entrada_susp_nome.delete(0, tk.END)
    entrada_susp_descricao.delete(0, tk.END)
    entrada_susp_observacoes.delete(0, tk.END)

    alibi_forte.set(False)

    tabela_suspeitos.selection_remove(
        tabela_suspeitos.selection()
    )


def atualizar_tabela_suspeitos():

    for item in tabela_suspeitos.get_children():

        tabela_suspeitos.delete(item)

    for suspeito in sistema.listar_suspeitos():

        confirmados, pendentes = sistema.pontos(suspeito.id)

        tabela_suspeitos.insert(
            "",
            "end",
            iid=suspeito.id,
            values=(
                suspeito.id,
                suspeito.nome,
                suspeito.descricao,
                "Sim" if suspeito.alibi_forte else "Não",
                confirmados,
                pendentes,
                suspeito.observacoes
            )
        )


def cadastrar_suspeito():

    try:

        sistema.cadastrar_suspeito(
            entrada_susp_id.get(),
            entrada_susp_nome.get(),
            entrada_susp_descricao.get(),
            alibi_forte.get(),
            entrada_susp_observacoes.get()
        )

        messagebox.showinfo(
            "Cadastro",
            "Suspeito cadastrado com sucesso!"
        )

        limpar_campos_suspeito()

        atualizar_tudo()

    except ValueError as erro:

        messagebox.showerror("Erro", str(erro))


def alterar_suspeito():

    id_suspeito = entrada_susp_id.get().strip()

    if id_suspeito == "":

        messagebox.showwarning(
            "Alteração",
            "Selecione na tabela o suspeito que deseja alterar."
        )

        return

    try:

        sistema.alterar_suspeito(
            id_suspeito,
            entrada_susp_nome.get(),
            entrada_susp_descricao.get(),
            alibi_forte.get(),
            entrada_susp_observacoes.get()
        )

        messagebox.showinfo(
            "Alteração",
            "Suspeito alterado com sucesso!"
        )

        limpar_campos_suspeito()

        atualizar_tudo()

    except ValueError as erro:

        messagebox.showerror("Erro", str(erro))


def excluir_suspeito():

    id_suspeito = entrada_susp_id.get().strip()

    if id_suspeito == "":

        messagebox.showwarning(
            "Exclusão",
            "Selecione na tabela o suspeito que deseja excluir."
        )

        return

    suspeito = sistema.buscar_suspeito(id_suspeito)

    if suspeito is None:

        messagebox.showwarning(
            "Exclusão",
            "Suspeito não encontrado."
        )

        return

    ligadas = len(
        sistema.evidencias_do_suspeito(suspeito.id)
    )

    aviso = (
        f"Deseja excluir o suspeito:\n\n"
        f"{suspeito.nome}\n\n"
        f"ID: {suspeito.id}?"
    )

    if ligadas > 0:

        aviso += (
            f"\n\nEle aparece em {ligadas} evidência(s). "
            f"A ligação será removida delas."
        )

    if not messagebox.askyesno("Confirmar exclusão", aviso):

        return

    try:

        sistema.excluir_suspeito(suspeito.id)

        messagebox.showinfo(
            "Exclusão",
            "Suspeito excluído com sucesso!"
        )

        limpar_campos_suspeito()

        atualizar_tudo()

    except ValueError as erro:

        messagebox.showerror("Erro", str(erro))


def selecionar_suspeito(event=None):

    selecionado = tabela_suspeitos.selection()

    if not selecionado:

        return

    suspeito = sistema.buscar_suspeito(selecionado[0])

    if suspeito is None:

        return

    preencher(entrada_susp_id, suspeito.id)
    preencher(entrada_susp_nome, suspeito.nome)
    preencher(entrada_susp_descricao, suspeito.descricao)
    preencher(entrada_susp_observacoes, suspeito.observacoes)

    alibi_forte.set(suspeito.alibi_forte)


botoes_suspeito = [
    ("Cadastrar", cadastrar_suspeito),
    ("Alterar", alterar_suspeito),
    ("Excluir", excluir_suspeito),
    ("Limpar", limpar_campos_suspeito),
]

for coluna, (texto, comando) in enumerate(botoes_suspeito):

    tk.Button(
        frame_botoes_suspeito,
        text=texto,
        width=15,
        command=comando
    ).grid(row=0, column=coluna, padx=5)


frame_tabela_suspeitos = tk.LabelFrame(
    aba_suspeitos,
    text="Suspeitos cadastrados (clique para editar)",
    padx=10,
    pady=10
)

frame_tabela_suspeitos.pack(padx=20, pady=5, fill="both", expand=True)

tabela_suspeitos = criar_tabela(
    frame_tabela_suspeitos,
    [
        ("id", "ID", 60, "center"),
        ("nome", "Nome", 180, "w"),
        ("descricao", "Descrição", 300, "w"),
        ("alibi", "Álibi forte", 90, "center"),
        ("confirmados", "Pontos (confirmadas)", 140, "center"),
        ("pendentes", "Pendentes", 90, "center"),
        ("observacoes", "Observações", 220, "w"),
    ],
    altura=12
)

tabela_suspeitos.bind("<<TreeviewSelect>>", selecionar_suspeito)


# ==========================================================
# ==========================================================
#  ABA 3 - RESULTADO DA INVESTIGAÇÃO
# ==========================================================
# ==========================================================

label_conclusao = tk.Label(
    aba_resultado,
    text="",
    font=("Arial", 15, "bold"),
    wraplength=1000,
    justify="center"
)

label_conclusao.pack(pady=(20, 5))

tk.Label(
    aba_resultado,
    text="Regra: cada evidência CONFIRMADA em que o suspeito aparece vale 1 ponto. "
         "Suspeitos com álibi forte ficam fora da conclusão.",
    font=("Arial", 10),
    fg="gray30"
).pack(pady=(0, 10))


frame_ranking = tk.LabelFrame(
    aba_resultado,
    text="Ranking de suspeitos",
    padx=10,
    pady=10
)

frame_ranking.pack(padx=20, pady=5, fill="x")

tabela_ranking = criar_tabela(
    frame_ranking,
    [
        ("posicao", "Posição", 70, "center"),
        ("nome", "Suspeito", 260, "w"),
        ("confirmados", "Pontos (confirmadas)", 160, "center"),
        ("pendentes", "Pendentes", 110, "center"),
        ("situacao", "Situação", 260, "w"),
    ],
    altura=7
)


frame_detalhes = tk.LabelFrame(
    aba_resultado,
    text="Evidências ligadas ao suspeito selecionado",
    padx=10,
    pady=10
)

frame_detalhes.pack(padx=20, pady=5, fill="both", expand=True)

caixa_detalhes = tk.Text(
    frame_detalhes,
    height=8,
    wrap="word",
    state="disabled"
)

caixa_detalhes.pack(fill="both", expand=True)


def mostrar_detalhes_suspeito(event=None):

    caixa_detalhes.config(state="normal")

    caixa_detalhes.delete("1.0", tk.END)

    selecionado = tabela_ranking.selection()

    if not selecionado:

        caixa_detalhes.insert(
            tk.END,
            "Selecione um suspeito no ranking para ver as evidências "
            "que o ligam ao caso."
        )

    else:

        suspeito = sistema.buscar_suspeito(selecionado[0])

        confirmadas = []
        pendentes = []

        if suspeito is not None:

            for evidencia in sistema.evidencias_do_suspeito(suspeito.id):

                pagina = (
                    f" (pág. {evidencia.pagina})"
                    if str(evidencia.pagina).strip() else ""
                )

                linha = f"  • {evidencia.id} - {evidencia.nome}{pagina}\n"

                if evidencia.confirmada:
                    confirmadas.append(linha)
                else:
                    pendentes.append(linha)

        caixa_detalhes.insert(
            tk.END,
            f"Confirmadas ({len(confirmadas)}):\n"
        )

        caixa_detalhes.insert(
            tk.END,
            "".join(confirmadas) or "  (nenhuma)\n"
        )

        caixa_detalhes.insert(
            tk.END,
            f"\nPendentes - não pontuam ({len(pendentes)}):\n"
        )

        caixa_detalhes.insert(
            tk.END,
            "".join(pendentes) or "  (nenhuma)\n"
        )

    caixa_detalhes.config(state="disabled")


def atualizar_resultado():

    anterior = tabela_ranking.selection()

    for item in tabela_ranking.get_children():

        tabela_ranking.delete(item)

    for posicao, item in enumerate(sistema.ranking(), start=1):

        suspeito = item["suspeito"]

        situacao = (
            "Descartado (álibi forte)"
            if suspeito.alibi_forte
            else "Em investigação"
        )

        tabela_ranking.insert(
            "",
            "end",
            iid=suspeito.id,
            values=(
                posicao,
                suspeito.nome,
                item["confirmados"],
                item["pendentes"],
                situacao
            )
        )

    # Mantém o suspeito selecionado, se ainda existir

    if anterior and tabela_ranking.exists(anterior[0]):

        tabela_ranking.selection_set(anterior[0])

    # Texto da conclusão

    resultado = sistema.conclusao()

    status = resultado["status"]

    nomes = ", ".join(s.nome for s in resultado["suspeitos"])

    pontos = resultado["pontos"]

    if status == "sem_suspeitos":

        texto, cor = "Nenhum suspeito cadastrado ainda.", "gray30"

    elif status == "sem_ativos":

        texto, cor = (
            "Todos os suspeitos foram descartados por álibi forte.",
            "gray30"
        )

    elif status == "sem_provas":

        texto, cor = (
            "Ainda não há evidências confirmadas ligadas aos suspeitos.",
            "gray30"
        )

    elif status == "empate":

        texto, cor = (
            f"Empate entre {nomes} com {pontos} ponto(s) confirmado(s).\n"
            f"Ainda não é possível apontar o culpado.",
            "#b36b00"
        )

    else:

        texto, cor = (
            f"Culpado apontado pelas evidências: {nomes}\n"
            f"({pontos} evidência(s) confirmada(s))",
            "#a00000"
        )

    label_conclusao.config(text=texto, fg=cor)

    mostrar_detalhes_suspeito()


tabela_ranking.bind("<<TreeviewSelect>>", mostrar_detalhes_suspeito)


# ==========================================================
# ATUALIZAR TUDO
# ==========================================================

def atualizar_tudo(event=None):

    atualizar_lista_suspeitos()

    atualizar_tabela()

    atualizar_tabela_suspeitos()

    atualizar_resultado()


abas.bind("<<NotebookTabChanged>>", atualizar_tudo)


# ==========================================================
# INICIAR PROGRAMA
# ==========================================================

atualizar_tudo()

janela.mainloop()
