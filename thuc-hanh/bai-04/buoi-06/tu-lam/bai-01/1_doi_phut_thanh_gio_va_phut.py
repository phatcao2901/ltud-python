def tach_gio_phut(tong_phut: int):
    so_gio = tong_phut // 60
    so_phut_con_lai = tong_phut % 60
    return so_gio,so_phut_con_lai
try:
    so_phut = int(input("Nhap so phut: "))
    if(so_phut < 0):
        print("Vui long nhap so khong am")
    else:
        so_gio, so_phut = tach_gio_phut(so_phut)
        print(f"So gio: {so_gio}, so phut: {so_phut}")
except ValueError:
    print("Can nhap so nguyen")