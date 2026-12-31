prime = [2, 3, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41, 43, 47, 49, 53, 55, 59, 61, 65]
raw = r"Coufhlj@bixm|UF\JCjP^P<"
flag = []

for i in range(0,len(prime)):
    flag.append(chr(ord(raw[i]) ^ prime[i]))

print("".join(flag))