sayi = int(input("Bir sayı gir: "))

asal_mi = True
i = 2

if sayi < 2:
    asal_mi = False

while i < sayi:
    if sayi % i == 0:
        asal_mi = False
        break
    i += 1

if asal_mi:
    print(sayi, "asal bir sayıdır.")
else:
    print(sayi, "asal değildir.")