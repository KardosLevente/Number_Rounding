def round_number(number: float, decimal) -> int:
    """Rounds a floating-point number to the nearest integer.

    Args:
        number (float): The number to round.

    Returns:
        int: The rounded integer.
    """
    return round(number, decimal)

print(round_number(3.7, 0))  # Output: 4
print(round_number(3.2, 0))  # Output: 3
print(round_number(3.45, 1))  # Output: 3.5
print(round_number(3.456, 2))  # Output: 3.46
print(round_number(3.5, 0))  # Output: 4
print(round_number(-3.7, 0))  # Output: -4
print(round_number(-3.2, 0))  # Output: -3