muc_tieu = int(input("so tien muc tieu "))
tien_moi_thang = int(input("tien gui moi thang "))

so_thang = 0
da_gui = 0

while da_gui < muc_tieu:
    da_gui += tien_moi_thang
    so_thang += 1

print(f"so thang can gui {so_thang}")
print(f"so tien da gui {da_gui}")