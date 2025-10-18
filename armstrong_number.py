def is_armstrong(n: int) -> bool:
    """
    Check if a number is an Armstrong number.
    An Armstrong number is a number that is equal to the sum of its own digits
    raised to the power of the number of digits.
    Example: 153 -> True (1^3 + 5^3 + 3^3 = 153)
    """
    digits = [int(d) for d in str(n)]
    power = len(digits)
    return sum(d**power for d in digits) == n

# Example usage
if __name__ == "__main__":
    num = 153
    print(f"{num} is Armstrong? {is_armstrong(num)}")  # True
