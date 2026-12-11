try:
    so_nguyen = int(input())
except ValueError:
    print("Cần nhập số nguyên")
else:
    if so_nguyen >= 18:
        print("truong thanh")
    else:
        print("chua truong thanh")