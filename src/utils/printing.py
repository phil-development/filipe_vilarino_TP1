from __future__ import annotations
from typing import Iterable
from models.task import Task
from utils.datetime_utils import format_date_br, format_datetime_br


def print_tasks_table(tasks: Iterable[Task]) -> None:
    """
    Renderiza as tarefas em uma tabela simples com colunas alinhadas.

    Usa diretamente os valores das Enums (status/urgência) para exibição,
    garantindo consistência com as strings em português definidas no modelo.
    """
    tasks = list(tasks)
    if not tasks:
        print("(Sem tarefas)\n")
        return

    headers = ["ID", "Descrição", "Criada em", "Prazo", "Urgência", "Status"]
    rows = []
    for t in tasks:
        rows.append([
            str(t.id),
            t.description,
            format_datetime_br(t.created_at),
            format_date_br(t.due_date),
            t.urgency.value,   # "BAIXA" | "MÉDIA" | "ALTA"
            t.status.value,    # "PENDENTE" | "CONCLUÍDA"
        ])

    col_widths = [
        max(len(h), max(len(r[i]) for r in rows))
        for i, h in enumerate(headers)
    ]

    def line(char: str = "-") -> str:
        return "+".join(char * (w + 2) for w in col_widths)

    # Cabeçalho
    print(line("="))
    print(
        "|" + "|".join(f" {headers[i].ljust(col_widths[i])} " for i in range(len(headers))) + "|")
    print(line("="))

    # Linhas
    for r in rows:
        print(
            "|" + "|".join(f" {r[i].ljust(col_widths[i])} " for i in range(len(headers))) + "|")
    print(line("-"))
    print()
