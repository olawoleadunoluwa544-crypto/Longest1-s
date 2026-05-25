n = int(input("Enter a number: "))
binary = bin(n)[2:]
max_count = 0
current = 0

for bit in binary:
    if bit == "1":
        current += 1
        if current > max_count:
            max_count = current
    else:
        current = 0

print("Binary:", binary)
print("Longest consecutive 1s:", max_count)
