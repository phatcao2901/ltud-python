try:
    n = int(input("nhap so nguyen n tu 1 den 20: "))
    celsius = range(0, n * 5, 5)
    fahrenheit = map(lambda c: c * 9 / 5 + 32, celsius)
    for stt, a in enumerate(fahrenheit, start=1):
        print(f"{stt} {a:.1f}")
except ValueError:
    print("loi")