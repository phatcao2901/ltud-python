try:
    so_nguyen = int(input())
except ValueError:
    print("Cần nhập số nguyên")
else:
    if so_nguyen % 2 == 0:
        print("so chan")
    else:
        print("so le")