
"""
    Returns the integer value formed by the rightmost set bit of n.
    Example: 12 (binary 1100) returns 4 (binary 0100).
    """
def get_rightmost_set_bit_value(n): 
    if n == 0:
        return 0
    # Bitwise AND of n and its 2's complement isolates the rightmost set bit
    return n & -n


num = 12
result = get_rightmost_set_bit_value(num)
print(f"Number: {num} (Binary: {bin(num)})")
print(f"Rightmost set bit value: {result} (Binary: {bin(result)})")
