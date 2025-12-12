def calculate_simple_interest(principal, rate, time):
    """
    Простые проценты: principal * rate * time / 100
    Все аргументы должны быть неотрицательными.
    Возвращает float.
    """
    for v in (principal, rate, time):
        if v < 0:
            raise ValueError("Аргументы должны быть неотрицательными")
    return float(principal * rate * time / 100)


def calculate_compound_interest(principal, rate, time, n=1):
    """
    Сложные проценты: principal * (1 + rate/(100*n))**(n*time)
    n должно быть целым положительным числом.
    Все числовые аргументы (кроме n) должны быть неотрицательными.
    Возвращает float.
    """
    if any(v < 0 for v in (principal, rate, time)):
        raise ValueError("Аргументы должны быть неотрицательными")
    if not isinstance(n, int) or n <= 0:
        raise ValueError("n должно быть целым положительным числом")
    return float(principal * (1 + rate / (100 * n)) ** (n * time))


def calculate_tax(amount, tax_rate):
    """
    Налог: amount * tax_rate / 100
    tax_rate должен быть между 0 и 100 (включительно).
    amount не должен быть отрицательным.
    Возвращает float.
    """
    if amount < 0:
        raise ValueError("Аргументы должны быть неотрицательными")
    if not (0 <= tax_rate <= 100):
        raise ValueError("tax_rate должен быть между 0 и 100")
    return float(amount * tax_rate / 100)