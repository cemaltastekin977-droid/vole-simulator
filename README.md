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