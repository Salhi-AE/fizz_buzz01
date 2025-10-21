def fact(n: int) -> int:
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact(n - 1)
    return 0
