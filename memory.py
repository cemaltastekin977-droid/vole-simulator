# memory.py - Memory, loader and file reading (Role A: Engin Gökce)
# 256 memory cells (00-FF), each 1 byte. Opcodes: 1, 2, 3, D, E, F
from float8 import decode_float8_bitwise

class Memory:
    def __init__(self, size=256):
        self.cells = [0] * size
        self.dirty_addrs = set()

    def read(self, addr):
        clean_addr = addr & 0xFF
        return self.cells[clean_addr]

    def write(self, addr, value):
        clean_addr = addr & 0xFF
        clean_value = value & 0xFF
        old_value = self.cells[clean_addr]
        self.cells[clean_addr] = clean_value
        if clean_value != old_value:
            self.dirty_addrs.add(clean_addr)

    def load_byte(self, addr, value):
        clean_addr = addr & 0xFF
        clean_value = value & 0xFF
        self.cells[clean_addr] = clean_value


def load_program(memory, filename):
    errors = []
    try:
        f = open(filename, encoding="utf-8", errors="replace")
    except OSError:
        errors.append(f"Cannot open file: '{filename}'")
        return errors
    with f:
        for line_no, line in enumerate(f, start=1):
            text = line.split(";")[0].strip()
            if text == "":
                continue
            if ":" not in text:
                errors.append(f"Line {line_no}: missing ':' in '{text}'")
                continue
            addr_text, value_text = text.split(":", 1)
            addr_text = addr_text.strip()
            value_text = value_text.strip()
            if len(addr_text) != 2:
                errors.append(f"Line {line_no}: invalid address '{text}'")
                continue
            if not all(c in "0123456789ABCDEFabcdef" for c in addr_text + value_text):
                errors.append(f"Line {line_no}: invalid hex value '{text}'")
                continue
            try:
                addr = int(addr_text, 16)
                value = int(value_text, 16)
            except ValueError:
                errors.append(f"Line {line_no}: invalid hex value '{text}'")
                continue
            if len(value_text) == 2:
                memory.load_byte(addr, value)
            elif len(value_text) == 4:
                memory.load_byte(addr, value >> 8)
                memory.load_byte(addr + 1, value & 0xFF)
            else:
                errors.append(f"Line {line_no}: invalid value length '{text}'")
    return errors


def execute_memory_op(cpu, ir):
    opcode = ir >> 12
    r = (ir >> 8) & 0xF
    x = (ir >> 4) & 0xF
    s = ir & 0xF
    xy = ir & 0xFF
    if opcode == 0x1:
        cpu.registers[r] = cpu.memory.read(xy)
        return f"R{r:X}={cpu.registers[r]:02X}"
    elif opcode == 0x2:
        cpu.registers[r] = xy
        return f"R{r:X}={cpu.registers[r]:02X}"
    elif opcode == 0x3:
        cpu.memory.write(xy, cpu.registers[r])
        return f"[{xy:02X}]={cpu.registers[r]:02X}"
    elif opcode == 0xD:
        cpu.registers[r] = cpu.memory.read(cpu.registers[s])
        return f"R{r:X}={cpu.registers[r]:02X}"
    elif opcode == 0xE:
        cpu.memory.write(cpu.registers[s], cpu.registers[r])
        return f"[{cpu.registers[s]:02X}]={cpu.registers[r]:02X}"
    elif opcode == 0xF:
        value = cpu.registers[r]
        if s == 0:
            text = f"{value:02X}"
        elif s == 1:
            if value >= 128:
                text = str(value - 256)
            else:
                text = str(value)
        elif s == 2:
            text = chr(value)
        elif s == 3:
            text = str(decode_float8_bitwise(value))
        else:
            text = f"{value:02X}"
        cpu.output.append(text)
        return f"output: {text}"