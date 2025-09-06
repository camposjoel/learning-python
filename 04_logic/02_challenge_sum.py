
def count_only_odd_numbers(number_list: list[int]) -> int:
    """
    Esta función devuelve la suma de todos los numeros pares de la lista
    """
    total = 0
    for num in number_list:
        if num % 2 == 0:
            total += num
    return total

list_example = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = count_only_odd_numbers(list_example)
print("Result", result)