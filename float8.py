# float8.py - 8-bit floating point (Role C: Cemal Taştekin)
# Format: 1 sign bit, 3-bit exponent (excess-4), 4-bit mantissa
def extract_fields_bitwise(byte_val):
    if isinstance(byte_val, str):
        if len(byte_val) != 8 or not all(b in "01" for b in byte_val):
            raise ValueError("Lütfen 8 bitlik sayı girin")
            byte_val = int(byte_val, 2)
    sign_bit = (byte_val >> 7) & 0b1
    exp_bits = (byte_val >> 4) & 0b00000111
    mant_bits = byte_val & 0b00001111
    return sign_bit, exp_bits, mant_bits
def decode_float8_bitwise(byte_val):
    sign_bit, exp_bits, mant_bits = extract_fields_bitwise(byte_val)
    sign = -1 if sign_bit == 1 else 1
    exponent = exp_bits - 4
    mantissa = mant_bits / 16.0
    return sign * mantissa * (2 ** exponent)
# Test inputs from textbook p.68, Q1
if __name__ == "__main__":
    ornekler = ["01001010", "01101101", "00111001", "11011100", "10101011"]
    for b in ornekler:
        print(f"{b}->{decode_float8_bitwise(int(b, 2))}")