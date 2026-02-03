import math


def get_rightmost_set_bit_position(n):
   
    if n == 0:
        return 0
    
    return int(math.log2(n & -n)) + 1


num = int(input("Enter number: "))

pos = get_rightmost_set_bit_position(num)

print(f"Number: {num} (Binary: {bin(num)})")

print(f"Rightmost set bit position: {pos}")

def get_rightmost_set_bit_position(n):
   
    if n == 0:
        return 0
    
    return int(math.log2(n & -n)) + 1


num = int(input("Enter number: "))

pos = get_rightmost_set_bit_position(num)

print(f"Number: {num} (Binary: {bin(num)})")

print(f"Rightmost set bit position: {pos}")
