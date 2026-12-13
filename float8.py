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
    # Truncate: int() drops extra bits, no rounding (textbook p.126)
    mant_bits = int(mag * 16) & 0b00001111
    exp_bits = (exponent + 4) & 0b00000111
    # Combine fields: sign, exponent, mantissa
    byte_val = (sign_bit << 7) | (exp_bits << 4) | mant_bits
    return byte_val
def add_float8_bitwise(byte_a, byte_b):
    if byte_a == 0:
        return byte_b
    if byte_b == 0:
        return byte_a
    sign_a, exp_bits_a, mant_a = extract_fields_bitwise(byte_a)
    sign_b, exp_bits_b, mant_b = extract_fields_bitwise(byte_b)
    if sign_a != sign_b:
        raise ValueError("Bu fonksiyon şu an sadece aynı işaretli sayıları destekler.")
    exp_a = exp_bits_a - 4
    exp_b = exp_bits_b - 4
    if exp_a < exp_b:
        diff = exp_b - exp_a
        mant_a >>= diff
        res_exp = exp_b
    elif exp_b < exp_a:
        diff = exp_a - exp_b
        mant_b >>= diff
        res_exp = exp_a
    else:
        res_exp = exp_a
    mant_sum = mant_a + mant_b
    if mant_sum >= 16:
        mant_sum >>= 1
        res_exp += 1
    if res_exp > 3:
        return "FLOAT OVERFLOW"
    exp_bits = (res_exp + 4) & 0b00000111
    mant_bits = mant_sum & 0b00001111
    return (sign_a << 7) | (exp_bits << 4) | mant_bits
# Tests (textbook p.65-68)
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
    add_testleri = [
        ("01101010", "00101000"),  # 2.5 + 0.125 -> 2.5 (p.68)
        ("00101000", "00101000"),  # 0.125 + 0.125 -> 0.25 (p.68)
        ("00111000", "01101010"),  # 0.25 + 2.5 -> 2.75 (p.68)
        ("11101010", "10101000"),  # -2.5 + -0.125 -> -2.5
        ("01111100", "01111100"),  # 6 + 6 -> FLOAT OVERFLOW
    ]
    for a, b in add_testleri:
        res = add_float8_bitwise(int(a, 2), int(b, 2))
        if isinstance(res, int):
            print(f"{a} + {b} -> {res:08b} (dec={decode_float8_bitwise(res)})")
        else:
            print(f"{a} + {b} -> {res}")