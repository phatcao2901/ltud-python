try:
    n = int(input("nhap so nguyen duong: "))
    for i in range(n, 0, -1):
        print(i)  
except ValueError:
  print("loi")