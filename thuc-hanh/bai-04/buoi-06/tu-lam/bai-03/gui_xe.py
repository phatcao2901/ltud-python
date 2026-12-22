def tinh_phi(so_gio):
    if(so_gio == 0):
        return("Mien phi")
    elif(so_gio == 1):
        return 5000
    else:
        kq = 5000 + (so_gio - 1) * 2000
        return kq