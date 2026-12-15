# cpu.py - Registers, PC, IR, fetch-decode-execute cycle (Role B: Ali Haydar Türkmenoğlu)
# Op-codes: 4, 5, 6, 7, 8, 9, A, B, C, invalid op-code, step limit (1000)
from float8 import add_float8_bitwise
from memory import execute_memory_op


def _format_out_mode(mode: int) -> str:
    modes = {
        0x0: "as hex",
        0x1: "as signed",
        0x2: "as char",
        0x3: "as float",
    }
    return modes.get(mode, "")


def disassemble(ir: int) -> str:
    opcode = (ir >> 12) & 0xF
    r = (ir >> 8) & 0xF
    s = (ir >> 4) & 0xF
    t = ir & 0xF
    xy = ir & 0xFF

    if opcode == 0x1:
        return f"LOAD R{r:X} <- [{xy:02X}]"
    if opcode == 0x2:
        return f"LOAD R{r:X} <- {xy:02X}"
    if opcode == 0x3:
        return f"STORE [{xy:02X}] <- R{r:X}"
    if opcode == 0x4:
        return f"MOVE R{t:X} <- R{s:X}"
    if opcode == 0x5:
        return f"ADD R{r:X} <- R{s:X} + R{t:X}"
    if opcode == 0x6:
        return f"FADD R{r:X} <- R{s:X} + R{t:X}"
    if opcode == 0x7:
        return f"OR R{r:X} <- R{s:X} | R{t:X}"
    if opcode == 0x8:
        return f"AND R{r:X} <- R{s:X} & R{t:X}"
    if opcode == 0x9:
        return f"XOR R{r:X} <- R{s:X} ^ R{t:X}"
    if opcode == 0xA:
        return f"ROR R{r:X}, {t:X}"
    if opcode == 0xB:
        return f"JMPEQ R{r:X}==R0 -> {xy:02X}"
    if opcode == 0xC:
        return "HALT"
    if opcode == 0xD:
        return f"LOAD R{r:X} <- [R{t:X}]"
    if opcode == 0xE:
        return f"STORE [R{t:X}] <- R{r:X}"
    if opcode == 0xF:
        suffix = _format_out_mode(t)
        return f"OUT R{r:X} {suffix}".strip()
    return f"UNK ({ir:04X})"


def _append_effect(effect: str, note: str) -> str:
    if not note:
        return effect
    return f"{effect}; {note}" if effect else note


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
            asm = disassemble(self.ir)
            effect = ""

            if opcode in (0x1, 0x2, 0x3, 0xD, 0xE):
                mem_effect = execute_memory_op(self, self.ir)
                if mem_effect:
                    effect = _append_effect(effect, str(mem_effect))

            elif opcode == 0x4:
                # 40RS: S register'ındaki değeri T register'ına kopyala
                self.registers[t] = self.registers[s] & 0xFF
                effect = _append_effect(effect, f"R{t:X}={self.registers[t]:02X}")
            elif opcode == 0x5:
                # 5RST: S + T (ikiye tümleyen 8-bit) -> R; taşmada programı durdurma
                val_s = self.registers[s] & 0xFF
                val_t = self.registers[t] & 0xFF
                signed_s = val_s - 0x100 if val_s >= 0x80 else val_s
                signed_t = val_t - 0x100 if val_t >= 0x80 else val_t
                signed_sum = signed_s + signed_t
                self.registers[r] = signed_sum & 0xFF
                effect = _append_effect(effect, f"R{r:X}={self.registers[r]:02X}")
                if signed_sum < -128 or signed_sum > 127:
                    effect = _append_effect(effect, "OVERFLOW")
            elif opcode == 0x6:
                # 6RST: S + T (floating-point) -> R
                try:
                    self.registers[r] = add_float8_bitwise(self.registers[s], self.registers[t]) & 0xFF
                    effect = _append_effect(effect, f"R{r:X}={self.registers[r]:02X}")
                except (OverflowError, ValueError, ArithmeticError):
                    effect = _append_effect(effect, "FLOAT OVERFLOW")
                    self.trace.append((self.steps, current_pc, self.ir, asm, effect))
                    return f"FLOAT OVERFLOW at PC={current_pc:02X}"
            elif opcode == 0x7:
                # 7RST: S OR T -> R
                self.registers[r] = (self.registers[s] | self.registers[t]) & 0xFF
                effect = _append_effect(effect, f"R{r:X}={self.registers[r]:02X}")
            elif opcode == 0x8:
                # 8RST: S AND T -> R
                self.registers[r] = (self.registers[s] & self.registers[t]) & 0xFF
                effect = _append_effect(effect, f"R{r:X}={self.registers[r]:02X}")
            elif opcode == 0x9:
                # 9RST: S XOR T -> R
                self.registers[r] = (self.registers[s] ^ self.registers[t]) & 0xFF
                effect = _append_effect(effect, f"R{r:X}={self.registers[r]:02X}")
            elif opcode == 0xA:
                # A0RX: R register'ını X (t) kez sağa bit döndür (8-bit)
                val = self.registers[r] & 0xFF
                shift = t & 0x7
                for _ in range(shift):
                    val = ((val >> 1) | ((val & 0x1) << 7)) & 0xFF
                self.registers[r] = val
                effect = _append_effect(effect, f"R{r:X}={self.registers[r]:02X}")
            elif opcode == 0xB:
                # BRXY: R == R0 ise PC = XY
                if self.registers[r] == self.registers[0]:
                    self.pc = xy & 0xFF
            elif opcode == 0xC:
                # C000: HALT
                self.trace.append((self.steps, current_pc, self.ir, asm, effect))
                return f"HALT at PC={current_pc:02X}"
            elif opcode == 0xF:
                mem_effect = execute_memory_op(self, self.ir)
                if mem_effect:
                    effect = _append_effect(effect, str(mem_effect))
            else:
                self.trace.append((self.steps, current_pc, self.ir, asm, effect))
                return f"INVALID INSTRUCTION at PC={current_pc:02X}"

            self.trace.append((self.steps, current_pc, self.ir, asm, effect))

        return f"STEP LIMIT REACHED at PC={self.pc:02X}"