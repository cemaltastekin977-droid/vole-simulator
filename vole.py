# vole.py - Command line and output (Role A: Engin Gökce)
# Usage: python vole.py program.txt [--trace] [--start XY]

import sys
from memory import Memory, load_program
from cpu import CPU


def main():
    args = sys.argv[1:]
    if len(args) == 0:
        print("Usage: python vole.py program.txt [--trace] [--start XY]")
        return
    filename = args[0]
    trace = "--trace" in args
    memory = Memory()
    errors = load_program(memory, filename)
    if errors:
        print("LOAD ERRORS:")
        for e in errors:
            print(f"  {e}")
        print(f"{len(errors)} error(s) found. Program not run.")
        return
    cpu = CPU(memory)
    result = cpu.run()
    print("OUTPUT:")
    for line in cpu.output:
        print(f"  {line}")
    print("FINAL STATE:")
    print(f"  {result}")
    regs = []
    for i in range(16):
        regs.append(f"R{i:X}={cpu.registers[i]:02X}")
    print("  " + " ".join(regs[:8]))
    print("  " + " ".join(regs[8:]))
    if memory.dirty_addrs:
        cells = []
        for a in sorted(memory.dirty_addrs):
            cells.append(f"[{a:02X}]={memory.read(a):02X}")
        print("  Changed memory: " + " ".join(cells))
    else:
        print("  Changed memory: none")

if __name__ == "__main__":
    main()