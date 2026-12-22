import sys

def generate_tables(filename="tables.s"):
    
    with open(filename, "w") as f:
        f.write(".section .data\n")
        

        f.write("\n.global add_table\nadd_table:\n")
        for y in range(256):       
            line_values = []
            for x in range(256):   
                res = (x + y) & 0xFF
                line_values.append(str(res))
            f.write(f"\t.byte {', '.join(line_values)}\n")


        f.write("\n.global sub_table\nsub_table:\n")
        for y in range(256):       
            line_values = []
            for x in range(256):   
                res = (x - y) & 0xFF
                line_values.append(str(res))
            f.write(f"\t.byte {', '.join(line_values)}\n")


        f.write("\n.global xor_table\nxor_table:\n")
        for y in range(256):
            line_values = []
            for x in range(256):
                res = x ^ y
                line_values.append(str(res))
            f.write(f"\t.byte {', '.join(line_values)}\n")

        f.write("\n.global cmp_table\ncmp_table:\n")
        for y in range(256):
            line_values = []
            for x in range(256):
                res = 1 if x == y else 0
                line_values.append(str(res))
            f.write(f"\t.byte {', '.join(line_values)}\n")

        f.write("\n.global gt_table\ngt_table:\n")
        for y in range(256): 
            line_values = []
            for x in range(256): 
                res = 1 if x > y else 0
                line_values.append(str(res))
            f.write(f"\t.byte {', '.join(line_values)}\n")
if __name__ == "__main__":
    generate_tables()