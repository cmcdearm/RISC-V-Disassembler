import numpy as np

def decode_instruction(instr): #find and return opcode
    opcode = instr & 0b1111111 #isolate opcode 

    if opcode == 0b0110011:
        decode_r_type(instr)
    elif opcode == 0b0000011:
        decode_i_type(instr)
    elif opcode == 0b0010011:
        decode_i_alu_type(instr)
    elif opcode == 0b0100011:
        decode_s_type(instr)
    elif opcode == 0b1100011:
        decode_sb_type(instr)
    elif opcode == 0b0110111:
        decode_u_type(instr)
    elif opcode == 0b0010111:
        decode_auipc_type(instr)
    else:
        print("Unknown instruction")


def decode_r_type(instr): #extracts instruction fields and prints
    #find rd, funct3, rs1, rs2 funct7
    print("R-type instruction detected")
  
    #use dictionaries to convert fields to human-readable data
    #returns full appended instruction

#similar design for each instruction decode
def decode_i_type(instr):
    print("I-type instruction detected")

def decode_i_alu_type(instr):
    print("I-type ALU instruction detected")

def decode_s_type(instr):
    print("S-type instruction detected")

def decode_sb_type(instr):
    print("SB-type instruction detected")

def decode_u_type(instr):
    print("U-type (LUI) instruction detected")

def decode_auipc_type(instr):
    print("U-type (AUIPC) instruction detected")

def main():
    instructions = np.fromfile('risc-v_instructions.bin', dtype=np.int32) #import 32bit integer, 1 instruction each

    for instr in instructions: #runs for each instruction in given file
        decode_instruction(instr)


if __name__ == "__main__":
    main()
