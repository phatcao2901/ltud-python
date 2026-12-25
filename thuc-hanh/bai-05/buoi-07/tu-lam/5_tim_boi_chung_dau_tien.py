a = int(input())
b = int(input())

boi = a if a > b else b
while True:
    if boi % a == 0 and boi % b == 0:
        break
    boi += 1

print(boi)