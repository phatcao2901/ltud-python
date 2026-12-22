tinh_ty_le = lambda so_phut_da_hoc, so_phut_muc_tieu: so_phut_da_hoc * 100 / so_phut_muc_tieu
try:
    
    so_phut_da_hoc = int(input("nhap so phut da hoc: "))
    so_phut_muc_tieu = int(input("nhap so phut muc tieu: "))
    if so_phut_da_hoc >= 0 and so_phut_muc_tieu > 0:
        ty_le = tinh_ty_le(so_phut_da_hoc, so_phut_muc_tieu)
        print(f"ty le: {ty_le:.2f}%")
    else:
        print("loi")

except ValueError:
    print("Can nhap so nguyen")