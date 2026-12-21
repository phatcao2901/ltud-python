try:
    so_nguyen_duong = int(input("nhap so nguyen duong co 3 chu so: "))
    if so_nguyen_duong < 0 or so_nguyen_duong < 100:
        print("Du lieu khong hop le")
    else:
        tram = so_nguyen_duong // 100
        chuc = (so_nguyen_duong // 10) % 10
        donvi = so_nguyen_duong % 10
        dao = donvi * 100 + chuc * 10 + tram
        print (f"so dao nguoc cua {so_nguyen_duong} la: {dao}")
        tong = tram + chuc + donvi 
        print (f"tong ba chu so: {tong}")
    if so_nguyen_duong == dao:
        print ("true")
    else:
        print ("false")
    if so_nguyen_duong == tram**3 + chuc**3 + donvi**3:
        print ("true")
    else:
        print("false")
except ValueError:
    print("Du lieu khong hop le")