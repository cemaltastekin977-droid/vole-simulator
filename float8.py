# float8.py - 8-bit floating point (Role C: Cemal Taştekin)
# Format: 1 sign bit, 3-bit exponent (excess-4), 4-bit mantissa
def decode_float8(bit_str):
    if len(bit_str) !=8 or not all(b in "01"for b in bit_str):
        raise ValueError("lütffen 8 bitlik 2 sayi girin")
    sign = -1 if bit_str[0]== "1" else 1
    expoment = int(bit_str[1:4],2) - 4
    mantissa = int(bit_str[4:8] , 2) /16.0
    return sign*mantissa*(2**expoment)
# Test inputs from textbook p.68, Q1
ornekler=["01001010", "01101101", "00111001", "11011100", "10101011"]
for b in ornekler:
    print(f"{b}->{decode_float8(b)}")

    
