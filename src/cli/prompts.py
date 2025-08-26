from __future__ import annotations
from typing import Optional, Iterable
from models.task import Urgency, Task
from utils.datetime_utils import parse_date_br
from utils.io_utils import input_non_empty, input_optional, input_choice, input_yes_no
from utils.printing import print_tasks_table


def ask_task_description() -> str:
    """
    Solicita a descrição da tarefa (obrigatória).
    Retorna a string informada pelo usuário.
    """
    return input_non_empty("Descrição da tarefa: ")


def ask_due_date() -> Optional[str]:
    """
    Solicita um prazo final (opcional) no formato BR (dd/mm/aaaa).

    Comportamento:
      - Entrada vazia → retorna None.
      - Formato inválido → pergunta se deseja tentar novamente.
        * Se 'não', retorna None (deixa em branco).
        * Se 'sim', pergunta novamente.
    """
    while True:
        text = input_optional("Prazo final (dd/mm/aaaa) — opcional: ")
        if text is None:
            return None
        if parse_date_br(text):
            return text

        print("⚠️  Data inválida. Use o formato dd/mm/aaaa.")
        retry = input_yes_no("Deseja tentar novamente?", default=True)
        if not retry:
            return None  # deixa em branco e segue


def ask_urgency() -> Urgency:
    """
    Solicita o nível de urgência: L/M/H → LOW/MEDIUM/HIGH.
    Retorna o valor correspondente ao mapeamento.
    """
    choice = input_choice(
        "Urgência [L]ow / [M]edium / [H]igh (padrão M): ",
        validator=lambda c: c in {"", "L", "M", "H"},
        error_msg="Escolha L, M, H ou Enter para padrão."
    )
    mapping = {"": Urgency.MEDIUM, "L": Urgency.LOW,
               "M": Urgency.MEDIUM, "H": Urgency.HIGH}
    return mapping[choice]


def show_and_ask_task_id(tasks: Iterable[Task], action_label: str) -> Optional[int]:
    """
    Exibe a lista de tarefas e solicita um ID para a ação desejada.

    Regras:
      - O usuário pode digitar 'V' para voltar ao menu anterior.
      - Se o ID não existir, pergunta se deseja tentar novamente.
        * Se 'não', retorna None (volta ao menu).
        * Se 'sim', pergunta novamente.

    Retorna:
        O ID selecionado (int) ou None se o usuário optar por voltar.
    """
    tasks = list(tasks)
    print_tasks_table(tasks)
    valid_ids = {t.id for t in tasks}

    while True:
        raw = input(
            f"Digite o ID da tarefa para {action_label} (ou 'V' para voltar): ").strip().upper()
        if raw == "V":
            return None

        if not raw.isdigit():
            print("⚠️  ID inválido. Digite um número inteiro.\n")
            continue

        chosen = int(raw)
        if chosen not in valid_ids:
            print(f"⚠️  ID {chosen} não existe na lista atual.")
            retry = input_yes_no("Deseja tentar novamente?", default=True)
            if not retry:
                return None
            continue

        return chosen
