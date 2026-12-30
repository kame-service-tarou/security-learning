flag_xor = "Fkwfdf|krdl~z"
flag = []
for i in range (0, len(flag_xor)):
    flag.append(chr((ord(flag_xor[i]) ^ 7)))

print("".join(flag))