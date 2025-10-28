def caching_fibonacci():
    """
    Повертає функцію fibonacci(n), яка обчислює n-те число Фібоначчі
    з використанням рекурсії та кешування результатів.
    """

    cache: dict = {}  # кеш для збереження вже обчислених значень

    def fibonacci(n: int):
        # Базові випадки
        if n <= 0:
            return 0
        if n == 1:
            return 1

        # Якщо значення вже є у кеші — повертаємо його
        if n in cache:
            return cache[n]

        # Інакше обчислюємо рекурсивно та додаємо в кеш
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    # Повертаємо внутрішню функцію (замикання)
    return fibonacci

# Приклад використання
fib = caching_fibonacci()
print(f'fib from 10 = {fib(10)}')  # 55
print(f'fib from 10 = {fib(15)}')  # 610
print(f'fib from 10 = {fib(30)}')  # 832040