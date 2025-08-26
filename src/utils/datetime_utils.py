from __future__ import annotations
from datetime import datetime
from typing import Optional


BR_DATE_FMT = "%d/%m/%Y"
BR_DATETIME_FMT = "%d/%m/%Y %H:%M:%S"


def parse_date_br(date_text: str) -> Optional[datetime]:
    """
    Converte uma string no formato dd/mm/aaaa para datetime.
    Retorna None se vazio ou inválido.
    """
    if not date_text:
        return None
    txt = date_text.strip()
    if not txt:
        return None
    try:
        return datetime.strptime(txt, BR_DATE_FMT)
    except ValueError:
        return None


def format_date_br(date: Optional[datetime]) -> str:
    """Formata uma data no padrão brasileiro dd/mm/aaaa. Retorna '-' se None."""
    if not date:
        return "-"
    return date.strftime(BR_DATE_FMT)


def format_datetime_br(dt: datetime) -> str:
    """Formata data e hora no padrão brasileiro dd/mm/aaaa HH:MM:SS."""
    return dt.strftime(BR_DATETIME_FMT)
