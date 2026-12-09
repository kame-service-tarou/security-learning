flag = [238, 55, 26, 13, 30, 30, 21, 56, 58, 43, 60, 40, 52, 45, 6, 47, 48, 33, 53, 51, 62, 24, 37, 61, 5, 56, 7, 23, 83, 123, 44, 56, 52, 24, 7, 23, 15]

key = ord("N") ^ 238

c_flag = []
c_flag_character = ""

for i in range(1, len(flag)):
    c_flag.append(chr(flag[i] ^ flag[i-1]))

print(c_flag)