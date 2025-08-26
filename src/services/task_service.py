from __future__ import annotations
from typing import List
from models.task import Task, TaskStatus, Urgency
from repositories.task_repository import TaskRepository


class TaskService:
    """
    Camada de serviço para regras de negócio das tarefas.
    Faz validações e orquestra as operações do repositório.
    """

    def __init__(self, repository: TaskRepository) -> None:
        self._repo = repository

    def create_task(self, description: str, due_date=None, urgency: Urgency = Urgency.MEDIUM) -> Task:
        """
        Cria e salva uma nova tarefa.

        Args:
            description: Descrição da tarefa.
            due_date: Data limite opcional.
            urgency: Nível de urgência (LOW/MEDIUM/HIGH) — valores exibidos em PT-BR.

        Returns:
            Task criada com ID atribuído.
        """
        description = (description or "").strip()
        if not description:
            raise ValueError("A descrição da tarefa não pode ser vazia.")

        new_task = Task(description=description,
                        due_date=due_date, urgency=urgency)
        return self._repo.add(new_task)

    def list_tasks(self, only_pending: bool = False) -> List[Task]:
        """
        Lista as tarefas, podendo filtrar apenas as pendentes.

        Args:
            only_pending: Se True, retorna apenas tarefas pendentes.
        """
        tasks = self._repo.list_all()
        return [t for t in tasks if t.status == TaskStatus.PENDING] if only_pending else tasks

    def mark_done(self, task_id: int) -> Task:
        """
        Marca uma tarefa como concluída.

        Raises:
            LookupError: se a tarefa não existir.
        """
        task = self._repo.get_by_id(task_id)
        if not task:
            raise LookupError("Tarefa não encontrada.")
        task.mark_done()
        self._repo.update(task)
        return task

    def remove(self, task_id: int) -> None:
        """
        Remove uma tarefa pelo ID.

        Raises:
            LookupError: se a tarefa não existir.
        """
        if not self._repo.exists(task_id):
            raise LookupError("Tarefa não encontrada.")
        self._repo.remove(task_id)
