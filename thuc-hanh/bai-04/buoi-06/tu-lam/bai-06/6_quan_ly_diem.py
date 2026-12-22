from hoc_tap.tinh_diem import tinh_trung_binh
from hoc_tap.xep_loai import xep_loai
try:
    a = float(input("nhap diem 1: "))
    b = float(input("nhap diem 2: "))
    c = float(input("nhap diem 3: "))
    if a < 0 or a > 10 or b < 0 or b > 10 or c < 0 or c > 10:
        print("Du lieu khong hop le")
    elif a * 2 % 1 != 0 or b * 2 % 1 != 0 or c * 2 % 1 != 0:
        print("Du lieu khong hop le")
    else:
        diem = tinh_trung_binh(a, b, c)
        loai = xep_loai(diem)
        print(f"{diem:.2f}")
        print(loai)
except ValueError:
    print("Can nhap so nguyen")