from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional


class TaskStatus(str, Enum):
    """Status de uma tarefa."""
    PENDING = "PENDENTE"
    DONE = "CONCLUÍDA"


class Urgency(str, Enum):
    """Nível de urgência de uma tarefa."""
    LOW = "BAIXA"
    MEDIUM = "MÉDIA"
    HIGH = "ALTA"


@dataclass
class Task:
    """
    Representa uma tarefa no sistema.

    Atributos:
        id: Identificador único (gerado pelo repositório).
        description: Texto descritivo da tarefa.
        created_at: Data e hora de criação.
        status: Status da tarefa (pendente/concluída).
        due_date: Prazo final da tarefa (opcional).
        urgency: Nível de urgência (baixa/média/alta).
    """
    description: str
    due_date: Optional[datetime] = None
    urgency: Urgency = Urgency.MEDIUM
    id: int = field(default=0)
    created_at: datetime = field(default_factory=datetime.now)
    status: TaskStatus = field(default=TaskStatus.PENDING)

    def mark_done(self) -> None:
        """Marca a tarefa como concluída."""
        self.status = TaskStatus.DONE

    @property
    def is_pending(self) -> bool:
        """Retorna True se a tarefa ainda está pendente."""
        return self.status == TaskStatus.PENDING
