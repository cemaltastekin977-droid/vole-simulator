# Vole Machine Simulator

COE101 Introduction to Computer Engineering – Final Project (Fall 2026-2027)
İstanbul Sağlık ve Teknoloji Üniversitesi

## Team Roles

| Role | Member | Files | Responsibilities |
|------|--------|-------|------------------|
| A · Memory and loader | Engin Gökce | memory.py, vole.py | Memory, file reading with error messages, --start, final-state printout, op-codes 1, 2, 3, D, E, F |
| B · CPU core | Ali Haydar Türkmenoğlu | cpu.py | Registers, PC, IR, fetch–decode–execute loop, disassembler, trace lines, op-codes 4, 5, 7, 8, 9, A, B, C, invalid op-code, step limit |
| C · Floating point and testing | Cemal Taştekin | float8.py, tests/ | 8-bit float encode/decode, op-code 6, overflow, automatic test runner, test report |

## Usage

    python vole.py program.txt [--trace] [--start XY]

Run all tests:

    python tests/run_tests.py

## Project Structure

    memory.py      - memory, loader, file parsing
    cpu.py         - registers, cycle, instructions
    float8.py      - 8-bit floating point
    vole.py        - command line, output
    tests/         - test programs with expected results + test runner
    samples/       - sample programs from the instructor
    docs/          - report and contribution log

## Module Interfaces

Registers, memory cells and addresses are Python `int` values between 0 and 255 (one byte).

### float8.py (Role C, Cemal)

| Function | Input | Output |
|----------|-------|--------|
| `add_float8_bitwise(byte_a, byte_b)` | two bytes | result byte; raises `OverflowError` if the exponent is above 3 |
| `decode_float8_bitwise(byte_val)` | one byte | Python `float`, only for printing (op-code F, X=3) |
| `encode_float8_bitwise(value)` | number | byte, truncated; raises `OverflowError` if the exponent is above 3 |
| `extract_fields_bitwise(byte_val)` | one byte | `(sign, exponent bits, mantissa bits)` |

### memory.py (Role A, Engin)

| Function / class | Input | Output |
|------------------|-------|--------|
| `Memory()` | - | 256 cells, all `0` |
| `memory.read(addr)` | address | byte |
| `memory.write(addr, value)` | address, byte | - (records the cell if its value changed) |
| `memory.load_byte(addr, value)` | address, byte | - (used by the loader, not recorded as a change) |
| `memory.dirty_addrs` | - | set of addresses changed while the program ran |
| `load_program(memory, filename)` | Memory object, file path | list of error messages; empty if the file is valid |
| `execute_memory_op(cpu, ir)` | CPU object, instruction | effect text for the trace (op-codes 1, 2, 3, D, E, F) |

### cpu.py (Role B, Ali)

| Function / class | Input | Output |
|------------------|-------|--------|
| `CPU(memory, start=0)` | Memory object, start address | - |
| `cpu.run()` | - | stop reason with PC, e.g. `"HALT at PC=0A"` |
| `cpu.registers` | - | list of 16 bytes |
| `cpu.steps` | - | number of executed steps |
| `cpu.output` | - | list of strings produced by op-code F |
| `cpu.trace` | - | list of `(step, pc, ir, asm, effect)` tuples |
| `disassemble(ir)` | instruction as `int` | string, e.g. `"ADD R2 <- R0 + R1"` |

### vole.py (Role A, Engin)

Reads the command line, calls `load_program`, creates the `CPU`, calls `run()`, then prints **OUTPUT**, **TRACE** (only with `--trace`) and **FINAL STATE**.
