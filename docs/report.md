# Vole Machine Simulator: Project Report

COE101 Introduction to Computer Engineering, Final Project, Fall 2026-2027
İstanbul Sağlık ve Teknoloji Üniversitesi

**Team:** Engin Gökce (Role A), Ali Haydar Türkmenoğlu (Role B), Cemal Taştekin (Role C)

## 1. What the program does

Our program simulates the simple computer from Appendix C of the textbook (Brookshear, *Computer Science: An Overview*). It has 16 one-byte registers, 256 one-byte memory cells, a program counter (PC) and a two-byte instruction register (IR). It supports op-codes 1 to C from the book and the three new op-codes of this project: D (indirect load), E (indirect store) and F (output).

It is started from the command line:

    python vole.py program.txt [--trace] [--start XY]

It prints the values written by op-code F (OUTPUT), optionally one line per executed step (TRACE), and finally why and where the program stopped, all registers and the changed memory cells (FINAL STATE).

## 2. How it works

**Loading (`memory.py`).** `load_program` reads the file line by line, removes comments after `;` and skips blank lines. A 4-digit value fills two cells and a 2-digit value fills one. A bad line does not stop the loader: its line number and the reason are added to a list. If the list is not empty, `vole.py` prints all the errors and does not run the program.

**Running (`cpu.py`).** `CPU.run` repeats the same cycle for every instruction:

1. **Fetch:** read the bytes at PC and PC+1 and combine them into IR.
2. **Increment:** add 2 to PC. PC is kept to one byte, so FE + 2 gives 00.
3. **Decode and execute:** split IR into the op-code and operands with shifts and masks, then run the instruction. A jump replaces PC.

Program and data share one memory, and every fetch reads from it. Because of this, a program can change its own instructions, and the new value is executed. The loop ends with HALT, an invalid instruction, a floating-point overflow, or the limit of 1000 steps.

**Floating point (`float8.py`).** A number is stored as 1 sign bit, a 3-bit exponent in excess-4 and a 4-bit mantissa. `add_float8_bitwise` uses only integer and bit operations:

1. Extract the fields of both numbers.
2. Shift both mantissas left by 4 guard bits.
3. Align the number with the smaller exponent by shifting its mantissa right.
4. Add the mantissas if the signs are equal; otherwise subtract the smaller from the larger.
5. Normalize the result.
6. Truncate the guard bits. Nothing is rounded.

An exponent above 3 stops the program with FLOAT OVERFLOW, and an exponent below -4 gives 0. Python's `float` type is used only to print a value for op-code F with X=3.

**Output (`vole.py`).** This file reads the command line, connects the modules and prints the results in the format of the expected-output video.

## 3. Who built what

| Member | Role | Files | Main work |
|--------|------|-------|-----------|
| Engin Gökce | A: Memory and loader | `memory.py`, `vole.py` | Memory class, program loader and its error messages, op-codes 1, 2, 3, D, E, F, `--start`, OUTPUT, TRACE and FINAL STATE printing |
| Ali Haydar Türkmenoğlu | B: CPU core | `cpu.py` | Registers, PC, IR, fetch-decode-execute loop, disassembler, trace records, op-codes 4, 5, 7, 8, 9, A, B, C, step limit, call to the floating-point module for op-code 6 |
| Cemal Taştekin | C: Floating point and testing | `float8.py`, `tests/run_tests.py` | Floating-point decoding, encoding and addition, overflow and zero handling, automatic test runner, test report |

Each member also wrote two test programs. Dates, hours and commits are in `docs/contribution_log.md`.

## 4. Problems we solved

**Bits lost during floating-point alignment (Cemal).** The first version of opposite-sign addition dropped bits as soon as a mantissa was shifted right. After the subtraction, normalization filled their places with zeros, so the result could be wrong. For example, 2½ + (-⅛) is exactly 2⅜, which truncates to 2¼. If the bits of ⅛ are dropped during alignment, nothing is subtracted and the result stays 2½. The solution was to add guard bits before the alignment and to truncate only at the very end, as the textbook describes on page 68.

**Crash on floating-point overflow (Cemal and Ali).** `float8.py` reported an overflow by raising an `OverflowError`, but `cpu.py` did not catch it, so the whole simulator crashed. Cemal showed the problem with a small program. Ali then added error handling to op-code 6, and the program now stops normally with `FLOAT OVERFLOW at PC=XY`.

**Wrong direction in MOVE (Ali).** Op-code 4 has the form `40RS` and copies R into S, while most other instructions write to the first register in the operand. The first version copied in the wrong direction. It was corrected and checked with the instruction `4012`.

**Trace format (Engin and Ali).** When Engin compared the trace of Sample 1 with the video, the effect column of op-codes 4 to A and the text of op-code F were different. He reported this to Ali, who updated the trace records and the disassembler.

**Test runner looked in the wrong folder (Cemal).** The first version of `run_tests.py` searched in `tests/tests`. The project root is now found from the location of the script itself.

**Crashes on unusual input (Engin).** A final check showed that the loader crashed on a folder or on a file that was not valid UTF-8, accepted values such as `0x12`, and that printing some characters could fail on non-UTF-8 terminals. Engin corrected these cases in `memory.py` and `vole.py` (commit 54d9bf5), and bad input is now reported without a crash.

## 5. Test report

`tests/run_tests.py` runs every `.txt` program in `tests/`, compares the output with the `.expected` file of the same name, and prints PASS, FAIL or SKIP. For a failed test it also shows the first different line. An optional `.args` file holds command-line options. The expected outputs were worked out by hand.

| Test | Author | What it checks |
|------|--------|----------------|
| `memory_indirect` | Engin | Op-codes D and E, and a program that changes its own instruction |
| `output_modes` | Engin | One-byte data lines, the four output modes, `--start` |
| `bitwise_rotate` | Ali | OR, AND, XOR, MOVE and ROTATE |
| `branch_add_overflow` | Ali | Two's complement overflow in integer ADD, and a jump that is taken |
| `float_order` | Cemal | Truncation, and how the order of additions changes the result |
| `float_overflow` | Cemal | Opposite signs, a zero result, and stopping on overflow |

**Result on 16 December 2026, with the final code:** 6 PASS, 0 FAIL, 0 SKIP. The outputs of the three sample programs were also compared with the video.

## 6. Known limitation

Floating-point addition is designed for normalized numbers. Some inputs that are not normalized may not follow the textbook method.

## 7. Use of AI

Each member's AI use is declared on their own DIR form. One commit (24bc9a0) contained a version of the floating-point addition written by AI. It went beyond the allowed limit, so Cemal replaced it with his own version in commit 5c3242f. AI also reviewed the final code and found the input problems described in section 4. It was used to draft the English text of this report from the team's contribution log and code.
