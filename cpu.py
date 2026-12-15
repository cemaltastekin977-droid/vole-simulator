# cpu.py - Registers, PC, IR, fetch-decode-execute cycle (Role B: Ali Haydar Türkmenoğlu)
# Op-codes: 4, 5, 6, 7, 8, 9, A, B, C, invalid op-code, step limit (1000)
from float8 import add_float8_bitwise
from memory import execute_memory_op


class CPU:
    def __init__(self, memory, start: int = 0):
        self.memory = memory
        self.registers = [0] * 16
        self.pc = start
        self.ir = 0
        self.steps = 0
        self.output = []
        self.trace = []

    def run(self):
        self.steps = 0
        while self.steps < 1000:
            current_pc = self.pc
            high_byte = self.memory.read(self.pc)
            low_byte = self.memory.read(self.pc + 1)
            self.ir = (high_byte << 8) | low_byte
            self.pc = (self.pc + 2) & 0xFF

            opcode = (self.ir >> 12) & 0xF
            r = (self.ir >> 8) & 0xF
            s = (self.ir >> 4) & 0xF
            t = self.ir & 0xF
            xy = self.ir & 0xFF

            self.steps += 1
            self.trace.append(
                f"PC={current_pc:02X} IR={self.ir:04X} OP={opcode:01X} R={r:01X} S={s:01X} T={t:01X} XY={xy:02X}"
            )
            if opcode in (0x1, 0x2, 0x3, 0xD, 0xE, 0xF):
                effect = execute_memory_op(self, self.ir)
                if effect:
                    self.trace[-1] += f" | {effect}"

            elif opcode == 0x4:
                # 40RS: S register'ındaki değeri T register'ına kopyala
                self.registers[t] = self.registers[s]
            elif opcode == 0x5:
                # 5RST: S + T (ikiye tümleyen 8-bit) -> R; taşmada programı durdurma
                val_s = self.registers[s] & 0xFF
                val_t = self.registers[t] & 0xFF
                signed_s = val_s - 0x100 if val_s >= 0x80 else val_s
                signed_t = val_t - 0x100 if val_t >= 0x80 else val_t
                signed_sum = signed_s + signed_t
                self.registers[r] = signed_sum & 0xFF
                if signed_sum < -128 or signed_sum > 127:
                    self.trace.append(f"OVERFLOW at PC={current_pc:02X}")
            elif opcode == 0x6:
                # 6RST: S + T (floating-point) -> R
                self.registers[r] = add_float8_bitwise(self.registers[s], self.registers[t]) & 0xFF
            elif opcode == 0x7:
                # 7RST: S OR T -> R
                self.registers[r] = (self.registers[s] | self.registers[t]) & 0xFF
            elif opcode == 0x8:
                # 8RST: S AND T -> R
                self.registers[r] = (self.registers[s] & self.registers[t]) & 0xFF
            elif opcode == 0x9:
                # 9RST: S XOR T -> R
                self.registers[r] = (self.registers[s] ^ self.registers[t]) & 0xFF
            elif opcode == 0xA:
                # A0RX: R register'ını X (t) kez sağa bit döndür (8-bit)
                val = self.registers[r] & 0xFF
                shift = t & 0x7
                for _ in range(shift):
                    val = ((val >> 1) | ((val & 0x1) << 7)) & 0xFF
                self.registers[r] = val
            elif opcode == 0xB:
                # BRXY: R == R0 ise PC = XY
                if self.registers[r] == self.registers[0]:
                    self.pc = xy & 0xFF
            elif opcode == 0xC:
                # C000: HALT
                return f"HALT at PC={current_pc:02X}"
            else:
                return f"INVALID INSTRUCTION at PC={current_pc:02X}"

        return "STEP LIMIT REACHED"