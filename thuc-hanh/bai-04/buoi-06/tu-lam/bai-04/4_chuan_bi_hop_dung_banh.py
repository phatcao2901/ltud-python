from dong_goi import tinh_dong_goi, SUC_CHUA_MAC_DINH
try:
    so_banh = int(input("nhap so banh: "))
    if(so_banh < 0):
        print("so banh khong hop le")
    else:
        so_hop, cho_trong = tinh_dong_goi(so_banh)
        print(SUC_CHUA_MAC_DINH)
        print(so_hop)
        print(cho_trong) 
except ValueError:
    print("can nhap so nguyen")