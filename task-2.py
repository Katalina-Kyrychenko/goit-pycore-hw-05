import re
from decimal import Decimal
from typing import Callable, Iterable, Generator

def generator_numbers(text: str) -> Generator[Decimal, None, None]:
    """
    Повертає генератор чисел (Decimal), що з'являються у тексті
    і чітко відокремлені пробілами з обох боків.
    Приклади збігів: ' 1000.01 ', ' -27.45 ', ' 324 '
    """
    pattern = r'\s([+-]?\d+(?:\.\d+)?)\s'
    for match in re.finditer(pattern, text):
        yield Decimal(match.group(1))


def sum_profit(text: str, func: Callable[[str], Iterable[Decimal]]) -> Decimal:
    """
    Використовує генератор чисел func(text) і повертає їх суму як Decimal.
    """
    return sum(func(text), Decimal('0'))

# Приклад використання
text = ("Загальний дохід працівника складається з декількох частин: "
        " 1000.01 як основний дохід, доповнений додатковими надходженнями "
        " 27.45 і 324.00 доларів.")

total_income = sum_profit(text, generator_numbers)

print(f"Загальний дохід: {total_income:.2f}")   # → Загальний дохід: 1351.46
