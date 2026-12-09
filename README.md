# Vole Machine Simulator

COE101 Introduction to Computer Engineering – Final Project (Fall 2026-2027)
İstanbul Sağlık ve Teknoloji Üniversitesi

## Team Roles

| Role | Member | Files | Responsibilities |
|------|--------|-------|------------------|
| A · Memory and loader | Engin Gökce| memory.py, vole.py | Memory, file reading with error messages, --start, final-state printout, op-codes 1, 2, 3, D, E, F |
| B · CPU core | Ali Haydar Türkmenoğlu | cpu.py | Registers, PC, IR, fetch–decode–execute loop, disassembler, trace lines, op-codes 4, 5, 7, 8, 9, A, B, C, invalid op-code, step limit |
| C · Floating point and testing | Cemal Taştekin | float8.py, tests/ | 8-bit float encode/decode, op-code 6, overflow, automatic test runner, test report |

## Usage

    python vole.py program.txt [--trace] [--start XY]

## Project Structure

    memory.py      - memory, loader, file parsing
    cpu.py         - registers, cycle, instructions
    float8.py      - 8-bit floating point
    vole.py        - command line, output
    tests/         - test programs with expected results + test runner
    samples/       - sample programs from the instructor
    docs/          - report and contribution log
    ## Module Interfaces (team agreement)

All values are Python `int` between 0 and 255 (one byte). Addresses are 0–255.

### float8.py — Role C (Cemal)

| Function | Input | Output | Used by |
|----------|-------|--------|---------|
| `float_add(a, b)` | two bytes | `(result_byte, overflow)` — `overflow` is `True` if exponent > 3 | cpu.py (op-code 6) |
| `float_to_value(byte)` | one byte | Python `float` (only for printing) | cpu.py / vole.py (op-code F, X=3) |

### memory.py — Role A (Engin)

| Function / class | Input | Output | Used by |
|------------------|-------|--------|---------|
| `Memory()` | – | 256 cells, all `0` | vole.py, cpu.py |
| `memory.read(addr)` | address | byte | cpu.py |
| `memory.write(addr, value)` | address, byte | – | cpu.py |
| `memory.changed_cells()` | – | `{address: value}` of every changed cell | vole.py (final state) |
| `load_program(filename)` | file path | `(memory, errors)` — `errors` is a list of `(line_number, message)`; empty if file is valid | vole.py |

### cpu.py — Role B (Ali)

| Function / class | Input | Output | Used by |
|------------------|-------|--------|---------|
| `CPU(memory, start=0)` | Memory object, start address | – | vole.py |
| `cpu.run()` | – | stop reason: `"HALT"`, `"STEP LIMIT REACHED"`, `"INVALID INSTRUCTION"` or `"FLOAT OVERFLOW"` | vole.py |
| `cpu.registers` | – | list of 16 bytes | vole.py (final state) |
| `cpu.pc` | – | byte | vole.py (final state) |
| `cpu.output` | – | list of strings printed by op-code F | vole.py |
| `cpu.trace` | – | list of trace lines (one per step) | vole.py (`--trace`) |
| `disassemble(ir)` | 2-byte instruction as int | string, e.g. `"ADD R2 <- R0 + R1"` | cpu.py (trace) |

### vole.py — Role A (Engin)

Reads the command line (`program.txt`, `--trace`, `--start XY`), calls `load_program`, creates `CPU`, calls `run()`, then prints **OUTPUT**, **TRACE** (only with `--trace`) and **FINAL STATE** in the exact format of the expected-output video.

> If anyone needs to change a name or return value, update this table first and tell the team.