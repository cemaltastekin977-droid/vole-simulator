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
def encode_float8_bitwise(value):
# Zero is a special case: all bits 0 (textbook p.66)
    if value == 0:
        return 0
    sign_bit = 1 if value < 0 else 0
    mag = abs(value)
    exponent = 0
# Normalize: bring mag into [0.5, 1) so the mantissa starts with 1
    while mag >= 1.0:
        mag /= 2.0
        exponent += 1
        if exponent > 3:
            return "FLOAT OVERFLOW"
    while mag < 0.5:
        mag *= 2.0
        exponent -= 1
        if exponent < -4:
            return 0
    mant_bits = int(mag * 16) & 0b00001111
 # Truncate: int() drops extra bits, no rounding (textbook p.126)   
    exp_bits = (exponent + 4) & 0b00000111
# Combine fields: sign | exponent | mantissa  
    byte_val = (sign_bit << 7) | (exp_bits << 4) | mant_bits
    return byte_val
if __name__ == "__main__":
    ornekler = ["01001010", "01101101", "00111001", "11011100", "10101011"]
    for b in ornekler:
        print(f"{b} -> {decode_float8_bitwise(int(b, 2))}")
    encode_testleri = [1.125, 0.375, 2.625, 0, -3.5, 100, 0.001]
    for val in encode_testleri:
        enc = encode_float8_bitwise(val)
        if isinstance(enc, int):
            print(f"encode({val}) -> {enc:08b} (0x{enc:02X}, dec={decode_float8_bitwise(enc)})")
        else:
            print(f"encode({val}) -> {enc}")