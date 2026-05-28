def dec_to_binary(n):
    '''Converts a non-negative decimal integer to its binary representation
    Args:
        n (int): The decimal integer to convert. Must be greater than or equal to 0.
    Returns:
        The binary string representation of the given integer.
    '''
    if n == 0:
        return '0'

    binary = ''
    while n > 0:
        binary += str(n % 2)
        n //= 2
    return binary[::-1]

def dec_to_oct(n):
    '''Converts a non-negative decimal integer to its octal representation
      Args:
          n (int): The decimal integer to convert. Must be greater than or equal to 0.
      Returns:
          The octal string representation of the given integer.
      '''
    if n == 0:
        return '0'

    solution_oct = ''
    while n > 0:
        solution_oct += str(n % 8)
        n //= 8

    return solution_oct[::-1]

def dec_to_hex(n):
    '''Converts a non-negative decimal integer to its hexadecimal representation
      Args:
          n (int): The decimal integer to convert. Must be greater than or equal to 0.
      Returns:
          The hexadecimal string representation of the given integer.
      '''
    if n == 0:
        return '0'

    sys_hex = '0123456789ABCDEF'
    solution_hex = ''
    while n > 0:
        solution_hex += sys_hex[n % 16]
        n //= 16

    return solution_hex[::-1]