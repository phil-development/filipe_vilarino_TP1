from __future__ import annotations
from typing import Callable, Optional


def input_non_empty(prompt: str) -> str:
    """
    Solicita uma string não vazia (remove espaços laterais).
    Continua perguntando até receber um valor válido.
    """
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Valor não pode ser vazio.\n")


def input_optional(prompt: str) -> Optional[str]:
    """
    Solicita uma string opcional.
    Retorna None se o usuário apenas pressionar Enter.
    """
    value = input(prompt).strip()
    return value or None


def input_int_in_range(prompt: str, min_value: int, max_value: int) -> int:
    """
    Solicita um número inteiro dentro do intervalo [min_value, max_value].
    Continua perguntando até receber um valor válido.
    """
    while True:
        raw = input(prompt).strip()
        if not raw.isdigit():
            print("Digite um número inteiro válido.\n")
            continue
        value = int(raw)
        if value < min_value or value > max_value:
            print(f"Escolha um número entre {min_value} e {max_value}.\n")
            continue
        return value


def input_choice(prompt: str, validator: Callable[[str], bool], error_msg: str) -> str:
    """
    Solicita um valor que satisfaça o validador informado.
    Retorna o valor quando validator(valor) == True; senão, exibe o erro e repete.
    """
    while True:
        choice = input(prompt).strip().upper()
        if validator(choice):
            return choice
        print(error_msg + "\n")


def input_yes_no(prompt: str, default: Optional[bool] = None) -> bool:
    """
    Faz uma pergunta de confirmação (sim/não).

    Aceita:
      - 'S'/'N' (português), 'Y'/'N' (inglês) ou Enter para usar o padrão.
    Retorna:
      - True para 'sim', False para 'não'.
    """
    suffix = ""
    if default is True:
        suffix = " [S/n]"
    elif default is False:
        suffix = " [s/N]"
    else:
        suffix = " [s/n]"

    while True:
        raw = input(prompt + suffix + ": ").strip().lower()
        if raw in ("s", "y", "sim", "yes"):
            return True
        if raw in ("n", "nao", "não", "no"):
            return False
        if raw == "" and default is not None:
            return default
        print("Por favor, responda com 's' (sim) ou 'n' (não).\n")
