def index_of_min(lst):
    """Возвращает индекс минимального элемента списка."""
    if not lst:
        raise ValueError("Список не должен быть пустым")
    min_index = 0
    for i in range(1, len(lst)):
        if lst[i] < lst[min_index]:
            min_index = i
    return min_index


def sort_numbers(s):
    """Принимает строку с числами через пробел,
    возвращает строку с числами по возрастанию."""
    return " ".join(str(n) for n in sorted(map(int, s.split())))
