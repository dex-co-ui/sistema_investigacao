import json
import os


class Evidencia:

    def __init__(
        self,
        id_evidencia,
        nome,
        descricao,
        pagina="",
        confirmada=False,
        observacoes=""
    ):
        self.id = id_evidencia
        self.nome = nome
        self.descricao = descricao
        self.pagina = pagina
        self.confirmada = confirmada
        self.observacoes = observacoes

    def para_dicionario(self):

        return {
            "id": self.id,
            "nome": self.nome,
            "descricao": self.descricao,
            "pagina": self.pagina,
            "confirmada": self.confirmada,
            "observacoes": self.observacoes
        }

    @classmethod
    def de_dicionario(cls, dados):

        return cls(
            dados["id"],
            dados["nome"],
            dados["descricao"],
            dados.get("pagina", ""),
            dados.get("confirmada", False),
            dados.get("observacoes", "")
        )


class SistemaEvidencias:

    def __init__(self, arquivo="evidencias.json"):

        self.arquivo = arquivo
        self.evidencias = []

        self.carregar()


    # ==========================================
    # SALVAR
    # ==========================================

    def salvar(self):

        dados = []

        for evidencia in self.evidencias:

            dados.append(
                evidencia.para_dicionario()
            )

        with open(
            self.arquivo,
            "w",
            encoding="utf-8"
        ) as arquivo:

            json.dump(
                dados,
                arquivo,
                ensure_ascii=False,
                indent=4
            )


    # ==========================================
    # CARREGAR
    # ==========================================

    def carregar(self):

        if not os.path.exists(self.arquivo):
            return

        try:

            with open(
                self.arquivo,
                "r",
                encoding="utf-8"
            ) as arquivo:

                dados = json.load(arquivo)

            self.evidencias = []

            for item in dados:

                evidencia = Evidencia.de_dicionario(item)

                self.evidencias.append(evidencia)

        except (json.JSONDecodeError, KeyError):

            self.evidencias = []


    # ==========================================
    # CADASTRAR
    # ==========================================

    def cadastrar(
        self,
        id_evidencia,
        nome,
        descricao,
        pagina="",
        confirmada=False,
        observacoes=""
    ):

        id_evidencia = str(
            id_evidencia
        ).strip()

        nome = str(nome).strip()

        descricao = str(descricao).strip()

        if id_evidencia == "":
            raise ValueError(
                "O ID não pode estar vazio."
            )

        if nome == "":
            raise ValueError(
                "O nome da evidência não pode estar vazio."
            )

        if descricao == "":
            raise ValueError(
                "A descrição da evidência não pode estar vazia."
            )

        if self.buscar(id_evidencia) is not None:

            raise ValueError(
                "Já existe uma evidência com esse ID."
            )

        nova_evidencia = Evidencia(
            id_evidencia,
            nome,
            descricao,
            pagina,
            confirmada,
            observacoes
        )

        self.evidencias.append(
            nova_evidencia
        )

        self.salvar()

        return nova_evidencia


    # ==========================================
    # LISTAR
    # ==========================================

    def listar(self):

        return self.evidencias.copy()


    # ==========================================
    # BUSCAR PELO ID
    # ==========================================

    def buscar(self, id_evidencia):

        id_evidencia = str(
            id_evidencia
        ).strip().lower()

        for evidencia in self.evidencias:

            if evidencia.id.lower() == id_evidencia:

                return evidencia

        return None


    # ==========================================
    # ALTERAR
    # ==========================================

    def alterar(
        self,
        id_evidencia,
        nome,
        descricao,
        pagina="",
        confirmada=False,
        observacoes=""
    ):

        evidencia = self.buscar(
            id_evidencia
        )

        if evidencia is None:

            raise ValueError(
                "Evidência não encontrada."
            )

        nome = str(nome).strip()
        descricao = str(descricao).strip()

        if nome == "":
            raise ValueError(
                "O nome da evidência não pode estar vazio."
            )

        if descricao == "":
            raise ValueError(
                "A descrição da evidência não pode estar vazia."
            )

        evidencia.nome = nome
        evidencia.descricao = descricao
        evidencia.pagina = pagina
        evidencia.confirmada = confirmada
        evidencia.observacoes = observacoes

        self.salvar()

        return evidencia


    # ==========================================
    # EXCLUIR PELO ID
    # ==========================================

    def excluir(self, id_evidencia):

        evidencia = self.buscar(
            id_evidencia
        )

        if evidencia is None:

            raise ValueError(
                "Evidência não encontrada."
            )

        self.evidencias.remove(
            evidencia
        )

        self.salvar()

        return True


    # ==========================================
    # LIMPAR
    # ==========================================

    def limpar(self):

        self.evidencias.clear()

        self.salvar()


    # ==========================================
    # QUANTIDADE
    # ==========================================

    def quantidade(self):

        return len(self.evidencias)