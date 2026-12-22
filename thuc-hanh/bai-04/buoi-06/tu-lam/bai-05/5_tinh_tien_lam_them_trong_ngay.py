def tinh_luong(so_gio,don_gia,he_so_tang_ca = 1.5):
    def tinh_tien_tang_ca(gio_tang_ca):
        return gio_tang_ca * don_gia * he_so_tang_ca
    if(so_gio < 8):
        tien_luong = so_gio * don_gia
        
    else:
        tien_luong = 8 * don_gia
        gio_tang_ca = so_gio - 8
        tien_tang_ca = tinh_tien_tang_ca(gio_tang_ca)
    tong_luong = tien_luong + tien_tang_ca
    return tien_luong, tien_tang_ca, tong_luong

try:
    so_gio = float(input("nhap so gio lam: "))
    don_gia = float(input("nhap so don gia moi gio: "))
    if(so_gio < 0 or don_gia < 0):
        print("Du lieu khong hop le")
    else:
        tien_luong,tien_tang_ca,tong_luong = tinh_luong(so_gio, don_gia)
        print(f"{tien_luong:.0f}")
        print(f"{tien_tang_ca:.0f}")
        print(f"{tong_luong:.0f}")

except ValueError:
    print("Can nhap so nguyen")