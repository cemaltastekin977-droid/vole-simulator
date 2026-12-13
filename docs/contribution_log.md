# Contribution Log

| Date | Member | What was done | Hours | Commit link |
|------|--------|---------------|-------|-------------|
| 09.12.2026 | Cemal Taştekin | Created GitHub account, set up Git and VS Code (GitHub sign-in, git config) | 0.5 | - |
| 09.12.2026 | Cemal Taştekin | Created private repository `vole-simulator` with README and Python .gitignore | 0.25 | [e28bde2](https://github.com/cemaltastekin977-droid/vole-simulator/commit/e28bde2) |
| 09.12.2026 | Cemal Taştekin | Cloned repo, created required project structure (memory.py, cpu.py, float8.py, vole.py, tests/, samples/, docs/) | 0.5 | [0e98883](https://github.com/cemaltastekin977-droid/vole-simulator/commit/0e98883) |
| 09.12.2026 | Cemal Taştekin | Wrote README (team roles, usage, structure) and started contribution log | 0.5 | [d54fac4](https://github.com/cemaltastekin977-droid/vole-simulator/commit/d54fac4) |
| 09.12.2026 | Cemal Taştekin | Invited team members, updated contribution log | 0.25 | [4438bc7](https://github.com/cemaltastekin977-droid/vole-simulator/commit/4438bc7)|
| 09.12.2026 | Cemal Taştekin | Proposed module interfaces in README (team agreement) | 0.5 | |
| 09.12.2026 | Cemal Taştekin | Created float8.py with module header, set up VS Code Source Control | 0.25 | |
| 09.12.2026 | Ali Haydar Türkmenoğlu | Accepted GitHub invitation, signed in to GitHub, cloned repo, set up Git user name and email | 0.5 | - |
| 09.12.2026 | Ali Haydar Türkmenoğlu | Added file header comment to cpu.py (role, op-codes, step limit) | 0.25 | [8d51bd0](https://github.com/cemaltastekin977-droid/vole-simulator/commit/8d51bd0) |
| 09.12.2026 | Engin Gökce | Installed Git, configured Git user name and e-mail, cloned the repository in VS Code | 0.5 | - |
| 09.12.2026 | Engin Gökce | Added module header comments to memory.py and vole.py | 0.25 | [c9820e2](https://github.com/cemaltastekin977-droid/vole-simulator/commit/c9820e2) |
| 10.12.2026 | Ali Haydar Türkmenoğlu | Added CPU class and init to cpu.py | 0.5 | [cbc0b2a](https://github.com/cemaltastekin977-droid/vole-simulator/commits/main/) |
| 10.12.2026 | Cemal Taştekin | float8.py: wrote decode_float8 function, verified with textbook examples (p.68, Q1); fixed indentation error | 1.5 | [6634c77](https://github.com/cemaltastekin977-droid/vole-simulator/commit/6634c77) |
| 10.12.2026 | Engin Gökce | Wrote Memory class: read, write (8-bit masking), load_byte, changed-cell tracking | 1 | [99d6d97](https://github.com/cemaltastekin977-droid/vole-simulator/commit/99d6d97) |
| 11.12.2026 | Ali Haydar Türkmenoğlu | Added fetch step in CPU.run (read 2 bytes, combine into IR, increment PC) | 0.5 | [https://github.com/cemaltastekin977-droid/vole-simulator/commit/26017d972e85724bf4062805f2c0b1b2992c7a8e] |
| 11.12.2026 | Engin Gökce | Added sample programs from video; wrote load_program: file reading, comment/blank line skipping, missing ':' and invalid hex error detection (matches Sample 3 output) | 2 | [f7be67d](https://github.com/cemaltastekin977-droid/vole-simulator/commit/f7be67d) |
| 11.12.2026 | Cemal Taştekin  | float8.py: refactored decode to take an integer (0–255) instead of a bit string; extracted sign, exponent and mantissa with bitwise operators (>>, &); split into extract_fields_bitwise and decode_float8_bitwise; removed duplicate/old code; moved tests under `if __name__ == "__main__"`; verified with textbook p.68 Q1 | 1.5 | [06f4e00](https://github.com/cemaltastekin977-droid/vole-simulator/commit/06f4e00) |
| 12.12.2026 | Engin Gökce | Finished load_program (load 2-/4-digit values into memory, address/value length checks, missing file handled without crash); added execute_memory_op with opcodes 1, 2, 3 (tested with CPU class) | 2 | [7a3c816](https://github.com/cemaltastekin977-droid/vole-simulator/commit/7a3c816) |
| 12.12.2026 | Ali Haydar Türkmenoğlu | Added decode and opcodes 4, 5, 7, 8, 9, A, B, C, invalid opcode and 1000-step limit in cpu.py | 1 | [https://github.com/cemaltastekin977-droid/vole-simulator/commits/main] |
| 12.12.2026 | Cemal Taştekin | float8.py: wrote encode_float8_bitwise (normalize so mantissa starts with 1, truncate with int(), FLOAT OVERFLOW if exponent > 3, 0 if exponent < -4, zero special case); combined fields with shift (<<) and OR; added comments; verified with textbook p.65–66 examples and p.68 Q2 (checked by hand) | 1 | [8385893](https://github.com/cemaltastekin977-droid/vole-simulator/commit/8385893) |
| 13.12.2026 | Ali Haydar Türkmenoğlu | Added execution trace logging in CPU.run and ran initial smoke test for cpu.py | 1 | [https://github.com/cemaltastekin977-droid/vole-simulator/commits/main/] |
| 13.12.2026 | Cemal Taştekin | float8.py: wrote add_float8_bitwise for same-sign numbers (decode, align by shifting the smaller mantissa right, add, normalize if sum needs 5 bits, FLOAT OVERFLOW if exponent > 3, zero handling); added tests with textbook p.68 examples (2.5 + 0.125 = 2.5, 0.125 + 0.125 = 0.25, 0.25 + 2.5 = 2.75); cleaned up file layout | 1 | [ae3ca76](https://github.com/cemaltastekin977-droid/vole-simulator/commit/ae3ca76) |

