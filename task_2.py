from typing import Callable
import re

def generate_numbers(text: str):
    fl = re.findall(r"\b\d+\.\d+\b",text)
    for num in fl:
        yield float(num)

def sum_profit(text: str, func: Callable) -> float:
    return sum(func(text))

# Текст для перевірки містить різні крайові випадки:
# - Валідні дробові числа: 20.12, 12.28, 2.9, 0.2, 5.5 (з крапкою пунктуації)
# - Невалідні (цілі або злиті з текстом): "20.2and", "333.", "2", "or4.4"
text = "20.12 or 20.2and 12.28 . 333. and 2.9 or 0.2 and 2 or4.4 and 5.5."

total_income = sum_profit(text, generate_numbers)
print(f"Загальна сума: {total_income}")
