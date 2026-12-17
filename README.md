<div align="center">

# 🔍 Sistema de Investigação

### Sherlock Holmes e a Ciência da Programação

*Um algoritmo investigativo em Python: organize evidências, levante suspeitos e deixe os dados falarem.*

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-Tkinter-8B1E3F)
![Dados](https://img.shields.io/badge/Dados-JSON-2E7D32)
![Status](https://img.shields.io/badge/Status-em%20desenvolvimento-F9A825)

</div>

---

## 📖 Sobre o projeto

Este é o projeto de lógica de programação, inspirado na ideia de que **Sherlock Holmes não resolve mistérios por sorte: ele executa um algoritmo mental**. O desafio é transformar esse raciocínio em código.

O sistema pega um caso de um conto de *As Aventuras de Sherlock Holmes* e permite:

1. registrar as **evidências** encontradas na leitura;
2. cadastrar os **suspeitos**;
3. ligar cada evidência aos suspeitos envolvidos;
4. apontar quem as provas confirmadas indicam, **sem adivinhar nada**.

> 🕵️ **Regra de ouro:** o sistema nunca chuta o culpado. A conclusão vem apenas de evidências **confirmadas** e de suspeitos **não descartados**.
> Este repositório contém a ferramenta, não a solução do caso.

---

## ✨ Funcionalidades

| Recurso | O que faz |
|---|---|
| 📂 **Banco de Evidências** | Cadastra, busca, altera e exclui evidências (ID, nome, descrição, página do livro, observações) |
| ✅ **Confirmação de provas** | Cada evidência pode estar *confirmada* ou *pendente* |
| 🧑‍🤝‍🧑 **Cadastro de Suspeitos** | Cadastra, altera e exclui suspeitos |
| 🔗 **Vínculo evidência ↔ suspeito** | Ao cadastrar uma evidência, marque quais suspeitos estão envolvidos |
| 🛡️ **Álibi forte** | Suspeitos com álibi forte são descartados da conclusão |
| 🏆 **Ranking automático** | Pontuação recalculada em tempo real a cada mudança |
| 🔎 **Detalhe por suspeito** | Mostra quais evidências (confirmadas e pendentes) ligam cada suspeito ao caso |
| 💾 **Salvamento automático** | Tudo é gravado em arquivos JSON, sem precisar de banco de dados |

---

## 🧠 Como a investigação funciona

A lógica de pontuação é simples e transparente:

```
para cada suspeito:
    pontos = número de evidências CONFIRMADAS em que ele aparece
    pendentes = número de evidências NÃO confirmadas em que ele aparece
```

| Situação | Resultado |
|---|---|
| Evidência **confirmada** com o suspeito marcado | **+1 ponto** |
| Evidência **pendente** com o suspeito marcado | Conta só como *pendente*, não pontua |
| Suspeito com **álibi forte** | Aparece no ranking, mas fica fora da conclusão |
| Dois ou mais suspeitos empatados no topo | O sistema informa o empate e **não aponta** ninguém |
| Nenhuma evidência confirmada | O sistema informa que ainda não há provas suficientes |

Como a pontuação é calculada a partir das evidências (e não armazenada), basta confirmar, alterar ou excluir uma evidência para o ranking se ajustar sozinho.

### Fluxo de raciocínio

```
Analisar evidência
   ├── Está confirmada?  ── não ──► fica como pendente (não pontua)
   └── sim
        ├── Suspeito tem álibi forte? ── sim ──► descartado da conclusão
        └── não ──► +1 ponto para cada suspeito envolvido
```

---

## 🖥️ Telas

A interface é dividida em três abas:

- **Evidências**: formulário completo, com seleção dos suspeitos envolvidos, e tabela com tudo o que já foi cadastrado.
- **Suspeitos**: cadastro de suspeitos com a pontuação de cada um à vista.
- **Resultado da Investigação**: conclusão do caso, ranking e lista de evidências por suspeito.

<!-- Para adicionar prints: salve as imagens em uma pasta docs/ e descomente as linhas abaixo
![Aba de evidências](docs/evidencias.png)
![Aba de resultado](docs/resultado.png)
-->

---

## 🚀 Como executar

### Requisitos

- **Python 3.8 ou superior**
- **Tkinter** (já vem instalado com o Python no Windows e no macOS)
  - No Linux (Debian/Ubuntu): `sudo apt install python3-tk`

Não há nenhuma biblioteca externa para instalar.

### Passo a passo

```bash
# 1. Clone o repositório
git clone https://github.com/dex-co-ui/sistema_investigacao.git

# 2. Entre na pasta
cd sistema_investigacao

# 3. Execute o programa
python interface.py
```

> No Windows, se `python` não funcionar, tente `py interface.py`.

Na primeira execução, os arquivos `evidencias.json` e `suspeitos.json` são criados automaticamente assim que você cadastrar algo.

### Dica de uso

1. Vá na aba **Suspeitos** e cadastre os personagens suspeitos.
2. Vá na aba **Evidências** e cadastre as provas, marcando os suspeitos envolvidos em cada uma.
3. Marque **Evidência confirmada** quando a pista estiver comprovada no texto.
4. Acompanhe a aba **Resultado da Investigação**.

---

## 🗂️ Estrutura do projeto

```
sistema_investigacao/
├── interface.py             # Interface gráfica (Tkinter) com as três abas
├── sistema_evidencias.py    # Regras do sistema: classes, validações, pontuação e conclusão
├── evidencias.json          # Evidências salvas (gerado pelo programa)
├── suspeitos.json           # Suspeitos salvos (gerado pelo programa)
├── .gitignore
└── README.md
```

### Organização do código

O código separa **interface** e **regras**, como pede a ideia de "modularizar a mente":

| Classe / módulo | Responsabilidade |
|---|---|
| `Evidencia` | Representa uma pista (com a lista de IDs dos suspeitos envolvidos) |
| `Suspeito` | Representa uma pessoa investigada (com o indicador de álibi forte) |
| `SistemaEvidencias` | Cadastro, busca, alteração, exclusão, persistência em JSON, `pontos()`, `ranking()` e `conclusao()` |
| `interface.py` | Apenas desenha a tela e chama o sistema; não contém regra de negócio |

---

## 🗃️ Formato dos dados

Os dados são salvos em JSON legível, que pode ser aberto em qualquer editor.

**`evidencias.json`**

```json
[
    {
        "id": "01",
        "nome": "Nome da evidência",
        "descricao": "O que foi observado",
        "pagina": "42",
        "confirmada": true,
        "observacoes": "Anotações do investigador",
        "suspeitos": ["1", "2"]
    }
]
```

**`suspeitos.json`**

```json
[
    {
        "id": "1",
        "nome": "Nome do suspeito",
        "descricao": "Quem é e qual a relação com o caso",
        "alibi_forte": false,
        "observacoes": ""
    }
]
```

---

## 🎯 Requisitos da atividade atendidos

- [x] Organização estruturada de evidências
- [x] Levantamento de hipóteses condicionais (suspeito ligado à evidência)
- [x] Eliminação de teorias inconsistentes (álibi forte e evidências não confirmadas)
- [x] Tomada de decisão baseada em dados reais
- [x] Validação de entradas inválidas e dados incompletos (campos obrigatórios, IDs duplicados, suspeitos inexistentes)

---

## 🛠️ Tecnologias

- [Python](https://www.python.org/)
- [Tkinter](https://docs.python.org/pt-br/3/library/tkinter.html) para a interface gráfica
- JSON para persistência dos dados

---

## 👤 Autor

Desenvolvido por [dex-co-ui](https://github.com/dex-co-ui) como projeto pessoal de lógica de programação.

<div align="center">

*"Quando você elimina o impossível, o que sobra, por mais improvável que seja, deve ser a verdade."*
**: Sherlock Holmes**

</div>
