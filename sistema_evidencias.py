import json
import os


class Suspeito:

    def __init__(
        self,
        id_suspeito,
        nome,
        descricao="",
        alibi_forte=False,
        observacoes=""
    ):
        self.id = id_suspeito
        self.nome = nome
        self.descricao = descricao
        self.alibi_forte = alibi_forte
        self.observacoes = observacoes

    def para_dicionario(self):

        return {
            "id": self.id,
            "nome": self.nome,
            "descricao": self.descricao,
            "alibi_forte": self.alibi_forte,
            "observacoes": self.observacoes
        }

    @classmethod
    def de_dicionario(cls, dados):

        return cls(
            dados["id"],
            dados["nome"],
            dados.get("descricao", ""),
            dados.get("alibi_forte", False),
            dados.get("observacoes", "")
        )


class Evidencia:

    def __init__(
        self,
        id_evidencia,
        nome,
        descricao,
        pagina="",
        confirmada=False,
        observacoes="",
        suspeitos=None
    ):
        self.id = id_evidencia
        self.nome = nome
        self.descricao = descricao
        self.pagina = pagina
        self.confirmada = confirmada
        self.observacoes = observacoes

        # Lista com os IDs dos suspeitos envolvidos nesta evidência
        self.suspeitos = list(suspeitos) if suspeitos else []

    def para_dicionario(self):

        return {
            "id": self.id,
            "nome": self.nome,
            "descricao": self.descricao,
            "pagina": self.pagina,
            "confirmada": self.confirmada,
            "observacoes": self.observacoes,
            "suspeitos": self.suspeitos
        }

    @classmethod
    def de_dicionario(cls, dados):

        return cls(
            dados["id"],
            dados["nome"],
            dados["descricao"],
            dados.get("pagina", ""),
            dados.get("confirmada", False),
            dados.get("observacoes", ""),
            dados.get("suspeitos", [])
        )


class SistemaEvidencias:

    def __init__(
        self,
        arquivo="evidencias.json",
        arquivo_suspeitos="suspeitos.json"
    ):

        self.arquivo = arquivo
        self.arquivo_suspeitos = arquivo_suspeitos

        self.evidencias = []
        self.suspeitos = []

        self.carregar()
        self.carregar_suspeitos()


    # ==========================================
    # SALVAR / CARREGAR EVIDÊNCIAS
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
    # SALVAR / CARREGAR SUSPEITOS
    # ==========================================

    def salvar_suspeitos(self):

        dados = []

        for suspeito in self.suspeitos:

            dados.append(
                suspeito.para_dicionario()
            )

        with open(
            self.arquivo_suspeitos,
            "w",
            encoding="utf-8"
        ) as arquivo:

            json.dump(
                dados,
                arquivo,
                ensure_ascii=False,
                indent=4
            )


    def carregar_suspeitos(self):

        if not os.path.exists(self.arquivo_suspeitos):
            return

        try:

            with open(
                self.arquivo_suspeitos,
                "r",
                encoding="utf-8"
            ) as arquivo:

                dados = json.load(arquivo)

            self.suspeitos = []

            for item in dados:

                suspeito = Suspeito.de_dicionario(item)

                self.suspeitos.append(suspeito)

        except (json.JSONDecodeError, KeyError):

            self.suspeitos = []


    # ==========================================
    # SUSPEITOS: CADASTRAR
    # ==========================================

    def cadastrar_suspeito(
        self,
        id_suspeito,
        nome,
        descricao="",
        alibi_forte=False,
        observacoes=""
    ):

        id_suspeito = str(id_suspeito).strip()
        nome = str(nome).strip()

        if id_suspeito == "":
            raise ValueError(
                "O ID do suspeito não pode estar vazio."
            )

        if nome == "":
            raise ValueError(
                "O nome do suspeito não pode estar vazio."
            )

        if self.buscar_suspeito(id_suspeito) is not None:
            raise ValueError(
                "Já existe um suspeito com esse ID."
            )

        novo_suspeito = Suspeito(
            id_suspeito,
            nome,
            str(descricao).strip(),
            alibi_forte,
            str(observacoes).strip()
        )

        self.suspeitos.append(novo_suspeito)

        self.salvar_suspeitos()

        return novo_suspeito


    # ==========================================
    # SUSPEITOS: LISTAR / BUSCAR
    # ==========================================

    def listar_suspeitos(self):

        return self.suspeitos.copy()


    def buscar_suspeito(self, id_suspeito):

        id_suspeito = str(
            id_suspeito
        ).strip().lower()

        for suspeito in self.suspeitos:

            if suspeito.id.lower() == id_suspeito:

                return suspeito

        return None


    # ==========================================
    # SUSPEITOS: ALTERAR
    # ==========================================

    def alterar_suspeito(
        self,
        id_suspeito,
        nome,
        descricao="",
        alibi_forte=False,
        observacoes=""
    ):

        suspeito = self.buscar_suspeito(id_suspeito)

        if suspeito is None:
            raise ValueError(
                "Suspeito não encontrado."
            )

        nome = str(nome).strip()

        if nome == "":
            raise ValueError(
                "O nome do suspeito não pode estar vazio."
            )

        suspeito.nome = nome
        suspeito.descricao = str(descricao).strip()
        suspeito.alibi_forte = alibi_forte
        suspeito.observacoes = str(observacoes).strip()

        self.salvar_suspeitos()

        return suspeito


    # ==========================================
    # SUSPEITOS: EXCLUIR
    # ==========================================

    def excluir_suspeito(self, id_suspeito):

        suspeito = self.buscar_suspeito(id_suspeito)

        if suspeito is None:
            raise ValueError(
                "Suspeito não encontrado."
            )

        # Remove o suspeito de todas as evidências em que aparecia

        afetadas = 0

        for evidencia in self.evidencias:

            if suspeito.id in evidencia.suspeitos:

                evidencia.suspeitos.remove(suspeito.id)

                afetadas += 1

        self.suspeitos.remove(suspeito)

        self.salvar_suspeitos()

        if afetadas > 0:
            self.salvar()

        return afetadas


    # ==========================================
    # AUXILIAR: VALIDA OS IDS DE SUSPEITOS
    # ==========================================

    def _normalizar_suspeitos(self, ids_suspeitos):

        normalizados = []

        for id_suspeito in (ids_suspeitos or []):

            suspeito = self.buscar_suspeito(id_suspeito)

            if suspeito is None:
                raise ValueError(
                    f"Suspeito '{id_suspeito}' não encontrado."
                )

            if suspeito.id not in normalizados:
                normalizados.append(suspeito.id)

        return normalizados


    # ==========================================
    # EVIDÊNCIAS: CADASTRAR
    # ==========================================

    def cadastrar(
        self,
        id_evidencia,
        nome,
        descricao,
        pagina="",
        confirmada=False,
        observacoes="",
        suspeitos=None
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

        suspeitos = self._normalizar_suspeitos(
            suspeitos
        )

        nova_evidencia = Evidencia(
            id_evidencia,
            nome,
            descricao,
            pagina,
            confirmada,
            observacoes,
            suspeitos
        )

        self.evidencias.append(
            nova_evidencia
        )

        self.salvar()

        return nova_evidencia


    # ==========================================
    # EVIDÊNCIAS: LISTAR / BUSCAR
    # ==========================================

    def listar(self):

        return self.evidencias.copy()


    def buscar(self, id_evidencia):

        id_evidencia = str(
            id_evidencia
        ).strip().lower()

        for evidencia in self.evidencias:

            if evidencia.id.lower() == id_evidencia:

                return evidencia

        return None


    # ==========================================
    # EVIDÊNCIAS: ALTERAR
    # ==========================================

    def alterar(
        self,
        id_evidencia,
        nome,
        descricao,
        pagina="",
        confirmada=False,
        observacoes="",
        suspeitos=None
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

        suspeitos = self._normalizar_suspeitos(
            suspeitos
        )

        evidencia.nome = nome
        evidencia.descricao = descricao
        evidencia.pagina = pagina
        evidencia.confirmada = confirmada
        evidencia.observacoes = observacoes
        evidencia.suspeitos = suspeitos

        self.salvar()

        return evidencia


    # ==========================================
    # EVIDÊNCIAS: EXCLUIR / LIMPAR / QUANTIDADE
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


    def limpar(self):

        self.evidencias.clear()

        self.salvar()


    def quantidade(self):

        return len(self.evidencias)


    # ==========================================
    # INVESTIGAÇÃO: EVIDÊNCIAS DE UM SUSPEITO
    # ==========================================

    def evidencias_do_suspeito(
        self,
        id_suspeito,
        apenas_confirmadas=False
    ):

        suspeito = self.buscar_suspeito(id_suspeito)

        if suspeito is None:
            return []

        resultado = []

        for evidencia in self.evidencias:

            if suspeito.id not in evidencia.suspeitos:
                continue

            if apenas_confirmadas and not evidencia.confirmada:
                continue

            resultado.append(evidencia)

        return resultado


    # ==========================================
    # INVESTIGAÇÃO: PONTUAÇÃO
    # ==========================================
    # Cada evidência CONFIRMADA em que o suspeito aparece
    # vale 1 ponto. Evidências ainda não confirmadas são
    # contadas à parte (pendentes) e NÃO entram na decisão.

    def pontos(self, id_suspeito):

        suspeito = self.buscar_suspeito(id_suspeito)

        if suspeito is None:
            raise ValueError(
                "Suspeito não encontrado."
            )

        confirmados = 0
        pendentes = 0

        for evidencia in self.evidencias:

            if suspeito.id in evidencia.suspeitos:

                if evidencia.confirmada:
                    confirmados += 1
                else:
                    pendentes += 1

        return confirmados, pendentes


    # ==========================================
    # INVESTIGAÇÃO: RANKING
    # ==========================================

    def ranking(self):

        itens = []

        for suspeito in self.suspeitos:

            confirmados, pendentes = self.pontos(
                suspeito.id
            )

            itens.append({
                "suspeito": suspeito,
                "confirmados": confirmados,
                "pendentes": pendentes
            })

        # Descartados (álibi forte) por último;
        # depois mais pontos confirmados primeiro.

        itens.sort(
            key=lambda item: (
                item["suspeito"].alibi_forte,
                -item["confirmados"],
                -item["pendentes"],
                item["suspeito"].nome.lower()
            )
        )

        return itens


    # ==========================================
    # INVESTIGAÇÃO: CONCLUSÃO
    # ==========================================
    # Retorna um dicionário com:
    #   status: sem_suspeitos | sem_ativos | sem_provas |
    #           empate | culpado
    #   suspeitos: lista de Suspeito (líderes)
    #   pontos: pontuação confirmada do(s) líder(es)

    def conclusao(self):

        if not self.suspeitos:

            return {
                "status": "sem_suspeitos",
                "suspeitos": [],
                "pontos": 0
            }

        ativos = [
            item for item in self.ranking()
            if not item["suspeito"].alibi_forte
        ]

        if not ativos:

            return {
                "status": "sem_ativos",
                "suspeitos": [],
                "pontos": 0
            }

        maior = max(
            item["confirmados"] for item in ativos
        )

        if maior == 0:

            return {
                "status": "sem_provas",
                "suspeitos": [],
                "pontos": 0
            }

        lideres = [
            item["suspeito"]
            for item in ativos
            if item["confirmados"] == maior
        ]

        if len(lideres) > 1:

            return {
                "status": "empate",
                "suspeitos": lideres,
                "pontos": maior
            }

        return {
            "status": "culpado",
            "suspeitos": lideres,
            "pontos": maior
        }
