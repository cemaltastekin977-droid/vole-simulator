# memory.py - Memory, loader and file reading (Role A: Engin Gökce)
# 256 memory cells (00-FF), each 1 byte. Opcodes: 1, 2, 3, D, E, F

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
    with open(filename) as f:
        for line_no, line in enumerate(f, start=1):
            text = line.split(";")[0].strip()
            if text == "":
                continue
            if ":" not in text:
                errors.append(f"Line {line_no}: missing ':' in '{text}'")
                continue
    return errors