"""
Домашнє завдання 1. Завдання 1 (обов'язкове).
Пошук максимального та мінімального елементів масиву
методом "розділяй і володарюй".

Складність алгоритму: O(n)
"""

from typing import List, Tuple


def find_min_max(arr: List[float]) -> Tuple[float, float]:
    """
    Знаходить мінімальний та максимальний елементи масиву,
    використовуючи рекурсивний підхід "розділяй і володарюй".

    :param arr: масив чисел довільної довжини
    :return: кортеж (мінімум, максимум)
    """
    if not arr:
        raise ValueError("Масив не повинен бути порожнім")

    def _find_min_max(low: int, high: int) -> Tuple[float, float]:
        # Базовий випадок: один елемент
        if low == high:
            return arr[low], arr[low]

        # Базовий випадок: два елементи
        if high - low == 1:
            if arr[low] < arr[high]:
                return arr[low], arr[high]
            return arr[high], arr[low]

        # Розділяй: ділимо масив навпіл
        mid = (low + high) // 2
        left_min, left_max = _find_min_max(low, mid)
        right_min, right_max = _find_min_max(mid + 1, high)

        # Володарюй (об'єднання результатів)
        return min(left_min, right_min), max(left_max, right_max)

    return _find_min_max(0, len(arr) - 1)


if __name__ == "__main__":
    test_cases = [
        [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5],
        [7],
        [4, 2],
        [-5, -1, -10, -3, 0, 8],
        [1.5, 2.7, -3.14, 42.0, 0.001],
        list(range(1, 100000)),
    ]

    for i, data in enumerate(test_cases, start=1):
        result = find_min_max(data)
        expected = (min(data), max(data))
        status = "OK" if result == expected else "FAIL"
        print(f"Тест {i}: масив довжиною {len(data)} -> min={result[0]}, max={result[1]} [{status}]")
