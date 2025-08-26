from __future__ import annotations
from typing import List, Optional
from models.task import Task


class TaskRepository:
    """
    Repositório em memória para armazenar tarefas.
    Responsável por gerar IDs e realizar operações CRUD.
    """

    def __init__(self) -> None:
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add(self, task: Task) -> Task:
        """Adiciona uma nova tarefa e gera um ID incremental."""
        task.id = self._next_id
        self._next_id += 1
        self._tasks.append(task)
        return task

    def list_all(self) -> List[Task]:
        """Lista todas as tarefas armazenadas."""
        return list(self._tasks)

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Busca uma tarefa pelo ID ou retorna None."""
        return next((t for t in self._tasks if t.id == task_id), None)

    def update(self, task: Task) -> None:
        """Atualiza uma tarefa existente (em memória não faz nada)."""
        return None

    def remove(self, task_id: int) -> bool:
        """Remove uma tarefa pelo ID. Retorna True se foi removida."""
        size_before = len(self._tasks)
        self._tasks = [t for t in self._tasks if t.id != task_id]
        return len(self._tasks) < size_before

    def exists(self, task_id: int) -> bool:
        """Verifica se uma tarefa com determinado ID existe."""
        return any(t.id == task_id for t in self._tasks)
