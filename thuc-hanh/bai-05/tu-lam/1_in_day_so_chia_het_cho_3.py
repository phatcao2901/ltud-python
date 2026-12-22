n = int(input())

ket_qua = []
for i in range(3, n + 1, 3):
    ket_qua.append(str(i))

if ket_qua:
    print(" ".join(ket_qua))
else:
    print("Khong co")