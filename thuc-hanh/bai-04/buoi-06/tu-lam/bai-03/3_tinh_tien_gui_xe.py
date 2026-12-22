import gui_xe as gx
try:
    so_gio = int(input("nhap so gio gui xe: "))
    kq = gx.tinh_phi(so_gio)
    print(kq)
except ValueError:
    print("can nhap so nguyen")