# vole.py - Command line and output (Role A: Engin Gökce)
# Usage: python vole.py program.txt [--trace] [--start XY]

import sys
from memory import Memory, load_program
from cpu import CPU


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = sys.argv[1:]
    if len(args) == 0:
        print("Usage: python vole.py program.txt [--trace] [--start XY]")
        return
    filename = args[0]
    trace = "--trace" in args
    start = 0
    if "--start" in args:
        i = args.index("--start")
        if i + 1 >= len(args):
            print("Error: --start needs an address, e.g. --start 10")
            return
        start_text = args[i + 1]
        if len(start_text) != 2:
            print(f"Error: invalid start address '{start_text}'")
            return
        try:
            start = int(start_text, 16)
        except ValueError:
            print(f"Error: invalid start address '{start_text}'")
            return
    memory = Memory()
    errors = load_program(memory, filename)
    if errors:
        print("LOAD ERRORS:")
        for e in errors:
            print(f"  {e}")
        print(f"{len(errors)} error(s) found. Program not run.")
        return
    cpu = CPU(memory, start)
    result = cpu.run()
    print("OUTPUT:")
    for line in cpu.output:
        print(f"  {line}")
    if trace:
        print("TRACE:")
        print("  STEP PC IR    INSTRUCTION            EFFECT")
        for step, pc, ir, asm, effect in cpu.trace:
            line = f"{step:6d} {pc:02X} {ir:04X}  {asm:<23}{effect}"
            print(line.rstrip())
    print("FINAL STATE:")
    print(f"  {result} after {cpu.steps} steps")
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