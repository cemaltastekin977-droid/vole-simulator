# float8.py - 8-bit floating point (Role C: Cemal Taştekin)
# Format: 1 sign bit, 3-bit exponent (excess-4), 4-bit mantissa

GUARD_BITS = 4
GUARD_MASK = (1 << GUARD_BITS) - 1
NORM_ONE = 1 << (3 + GUARD_BITS)  # 4-bit mantisin 4 bit genişletilmiş halindeki en yüksek bit (bit 7 -> 0b10000000)
OVERFLOW_LIMIT = 1 << (4 + GUARD_BITS)  # 16 << 4 = 256


def extract_fields_bitwise(byte_val):
    if isinstance(byte_val, str):
        if len(byte_val) != 8 or not all(b in "01" for b in byte_val):
            raise ValueError("Lütfen 8 bitlik sayı girin")
        byte_val = int(byte_val, 2)
    byte_val = int(byte_val) & 0xFF
    sign_bit = (byte_val >> 7) & 0b1
    exp_bits = (byte_val >> 4) & 0b00000111
    mant_bits = byte_val & 0b00001111
    return sign_bit, exp_bits, mant_bits


def decode_float8_bitwise(byte_val):
    sign_bit, exp_bits, mant_bits = extract_fields_bitwise(byte_val)
    if sign_bit == 0 and exp_bits == 0 and mant_bits == 0:
        return 0.0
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
            raise OverflowError("FLOAT OVERFLOW")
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
    byte_a = int(byte_a) & 0xFF
    byte_b = int(byte_b) & 0xFF

    # Sadeleştirilmiş sıfır kontrolleri: tümü 0 -> 00000000
    if byte_a == 0 and byte_b == 0:
        return 0
    if byte_a == 0:
        return byte_b
    if byte_b == 0:
        return byte_a

    sign_a, exp_bits_a, mant_a = extract_fields_bitwise(byte_a)
    sign_b, exp_bits_b, mant_b = extract_fields_bitwise(byte_b)

    if mant_a == 0 and mant_b == 0:
        return 0
    if mant_a == 0:
        return byte_b
    if mant_b == 0:
        return byte_a

    exp_a = exp_bits_a - 4
    exp_b = exp_bits_b - 4

    # Hizalamadan önce mantilleri koruma bitleriyle genişlet
    mant_a <<= GUARD_BITS
    mant_b <<= GUARD_BITS

    # 1. Üsleri hizala: küçük üslü sayının mantisini sağa kaydır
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

    # 2. İşaret durumuna göre büyüklük işlemini yap
    if sign_a == sign_b:
        mag_res = mant_a + mant_b
        res_sign = sign_a
    else:
        if mant_a > mant_b:
            mag_res = mant_a - mant_b
            res_sign = sign_a
        elif mant_b > mant_a:
            mag_res = mant_b - mant_a
            res_sign = sign_b
        else:
            # Eşit büyüklükte zıt işaretli sayılar -> 00000000 (eksi sıfır üretme)
            return 0

    # 3. Tek birleşik normalizasyon: taşma varsa sağa kaydır, küçükse sola kaydır
    while mag_res >= OVERFLOW_LIMIT:
        mag_res >>= 1
        res_exp += 1

    while mag_res > 0 and (mag_res & NORM_ONE) == 0:
        mag_res <<= 1
        res_exp -= 1

    if mag_res == 0 or res_exp < -4:
        return 0
    if res_exp > 3:
        raise OverflowError("FLOAT OVERFLOW")

    # 4. Kesme (guard bitlerini atma) ve paketleme
    mant_bits = (mag_res >> GUARD_BITS) & 0b00001111
    exp_bits = (res_exp + 4) & 0b00000111
    return (res_sign << 7) | (exp_bits << 4) | mant_bits


# Alias: cpu.py veya ekip arkadaşın add adını ararsa doğrudan kullanabilir
add = add_float8_bitwise


# Tests (textbook p.65-68)
if __name__ == "__main__":
    ornekler = ["01001010", "01101101", "00111001", "11011100", "10101011"]
    for b in ornekler:
        print(f"{b} -> {decode_float8_bitwise(int(b, 2))}")

    encode_testleri = [1.125, 0.375, 2.625, 0, -3.5, 100, 0.001]
    for val in encode_testleri:
        try:
            enc = encode_float8_bitwise(val)
            print(f"encode({val}) -> {enc:08b} (0x{enc:02X}, dec={decode_float8_bitwise(enc)})")
        except OverflowError:
            print(f"encode({val}) -> FLOAT OVERFLOW")

    add_testleri = [
        ("01101010", "00101000"),  # 2.5 + 0.125 -> kesme ile 2.5 (01101010)
        ("00101000", "00101000"),  # 0.125 + 0.125 -> 0.25 (00111000)
        ("00111000", "01101010"),  # 0.25 + 2.5 -> 2.75 (01101011)
        ("11101010", "10101000"),  # -2.5 + (-0.125) -> -2.5 (11101010)
        ("01111100", "01111100"),  # overflow testi
        ("01101011", "11101010"),  # zıt işaret: 2.75 + (-2.5) = 0.25 -> 00111000
        ("01101010", "11101010"),  # zıt işaret eşit büyüklük: 2.5 + (-2.5) -> 00000000
    ]
    for a, b in add_testleri:
        try:
            res = add_float8_bitwise(int(a, 2), int(b, 2))
            print(f"{a} + {b} -> {res:08b} (dec={decode_float8_bitwise(res)})")
        except OverflowError:
            print(f"{a} + {b} -> FLOAT OVERFLOW")