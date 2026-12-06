def to_base4(n):
    if n == 0:
        return "0"

    result = ""

    while n > 0:
        digit = n % 4
        result = str(digit) + result
        n //= 4

    return result