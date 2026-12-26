"""Reconstructed helpers based on Tudor's original numeric implementation."""
import re


def to_octal(value: int) -> int:
    if value < 0:
        raise ValueError("Input must be non-negative.")
    octal_value = 0
    place = 1
    while value > 0:
        remainder = value % 8
        octal_value += remainder * place
        value //= 8
        place *= 10
    return octal_value


def replace_digit(number: int, d1: int, d2: int) -> int:
    if number == 0:
        return d2 if d1 == 0 else 0
    new_num = 0
    cop = number
    pz = 1
    while cop:
        uc = d2 if cop % 10 == d1 else cop % 10
        new_num += uc * pz
        cop //= 10
        pz *= 10
    return new_num


def apply_button(value: int, button: str) -> int:
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        d1, d2 = map(int, button.split("->"))
        return replace_digit(value, d1, d2)
    if button == "bksp":
        return value // 10
    if button == "oct":
        return to_octal(value)
    return int(str(value) + button)


def read_button(button_str: str) -> str:
    parsed_button = ""
    for ch in button_str:
        if ch != "[" and ch != "]":
            parsed_button += ch
    return parsed_button


def parse_buttons(text: str) -> list[str]:
    return [read_button(b) for b in re.findall(r"\[[^\[\]]+\]", text)]
