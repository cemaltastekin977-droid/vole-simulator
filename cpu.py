# cpu.py - Registers, PC, IR, fetch-decode-execute cycle (Role B: Ali Haydar Türkmenoğlu)
# Op-codes: 4, 5, 7, 8, 9, A, B, C, invalid op-code, step limit (1000)
class CPU:
    def __init__(self, memory, start: int = 0):
        self.memory = memory
        self.registers = [0] * 16  
        self.pc = start             
        self.ir = 0                 
        self.output = []            
        self.trace = []             

    def run(self):
        high_byte = self.memory.read(self.pc)
        low_byte = self.memory.read(self.pc + 1)
        self.ir = (high_byte << 8) | low_byte
        self.pc = (self.pc + 2) & 0xFF

     

