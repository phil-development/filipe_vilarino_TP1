from __future__ import annotations
from models.task import Urgency
from repositories.task_repository import TaskRepository
from services.task_service import TaskService
from utils.datetime_utils import parse_date_br
from utils.printing import print_tasks_table
from utils.io_utils import input_int_in_range
from .prompts import ask_task_description, ask_due_date, ask_urgency, show_and_ask_task_id
from utils import messages


def run_app() -> None:
    """
    Ponto de entrada da aplicação de linha de comando (CLI).
    Mantém um menu em loop e delega as operações à camada de serviço.
    """
    repository = TaskRepository()
    service = TaskService(repository)

    while True:
        print_menu()
        option = input_int_in_range("Escolha uma opção: ", 1, 5)
        print()

        try:
            if option == 1:
                handle_add_task(service)
            elif option == 2:
                handle_list_tasks(service)
            elif option == 3:
                handle_mark_done(service)
            elif option == 4:
                handle_remove_task(service)
            elif option == 5:
                print(messages.EXIT_MESSAGE)
                break

        except (ValueError, LookupError) as ex:
            print(f"⚠️  {ex}\n")


def print_menu() -> None:
    """Exibe o menu principal da aplicação."""
    print("========================")
    print("      TASK MANAGER      ")
    print("========================")
    print("1) Adicionar tarefa")
    print("2) Listar tarefas")
    print("3) Marcar tarefa como concluída")
    print("4) Remover tarefa")
    print("5) Sair")
    print("========================")


def handle_add_task(service: TaskService) -> None:
    """
    Fluxo de adição de nova tarefa:
      - Coleta descrição, prazo (opcional) e urgência.
      - Cria a tarefa.
      - Exibe a lista completa após a criação.
    """
    description = ask_task_description()
    due_date_txt = ask_due_date()
    urgency = ask_urgency()

    due_dt = parse_date_br(due_date_txt) if due_date_txt else None
    created = service.create_task(
        description=description, due_date=due_dt, urgency=urgency)

    print(messages.TASK_CREATED.format(id=created.id))
    print(messages.LIST_HEADER)
    print_tasks_table(service.list_tasks())


def handle_list_tasks(service: TaskService) -> None:
    """Lista todas as tarefas."""
    tasks = service.list_tasks()
    print_tasks_table(tasks)


def handle_mark_done(service: TaskService) -> None:
    """
    Marca uma tarefa como concluída:
      - Exibe a lista atual.
      - Solicita o ID (com opção de voltar).
      - Aplica a alteração e mostra a lista completa.
    """

    tasks = service.list_tasks()
    if not tasks:
        print(messages.NO_TASKS_TO_COMPLETE)
        return

    task_id = show_and_ask_task_id(tasks, action_label="concluir")
    if task_id is None:
        print(messages.RETURNING_MENU)
        return

    updated = service.mark_done(task_id)
    print(messages.TASK_MARKED_DONE.format(id=updated.id))
    print(messages.LIST_HEADER)
    print_tasks_table(service.list_tasks())


def handle_remove_task(service: TaskService) -> None:
    """
    Remove uma tarefa:
      - Exibe a lista atual.
      - Solicita o ID (com opção de voltar).
      - Remove e mostra a lista completa.
    """

    tasks = service.list_tasks()
    if not tasks:
        print(messages.NO_TASKS_TO_REMOVE)
        return

    task_id = show_and_ask_task_id(tasks, action_label="remover")
    if task_id is None:
        print(messages.RETURNING_MENU)
        return

    service.remove(task_id)
    print(messages.TASK_REMOVED.format(id=task_id))
    print(messages.LIST_HEADER)
    print_tasks_table(service.list_tasks())
