DON_GIA_MAC_DINH = 500
def tinh_tien_in(so_trang, don_gia = DON_GIA_MAC_DINH):
    """Tra ve tien in theo so trang va don gia."""
    return so_trang * don_gia

def tinh_thanh_toan(so_trang, don_gia = DON_GIA_MAC_DINH, phi_dong_gay = 10000):
    """Tra ve tien in va tong tien sau phi dong gay."""
    tien_in = tinh_tien_in(so_trang,don_gia)
    return tien_in,tien_in + phi_dong_gay

if __name__ == "__main__":
    print(tinh_tien_in(10))