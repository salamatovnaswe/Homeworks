# 1
def qaytim(berildi, narx):
    """Xaridorga qaytariladigan pulni hisoblaydi"""
    return berildi - narx
print(qaytim(50_000, 37_000))
print(qaytim.__doc__)

# 2
def navbat(*xaridorlar):
    for xaridor in xaridorlar:
        print("Navbatda: ", xaridor)
navbat("Ali", "Vali", "Gul")

# 3
def arzonlar(*narxlar):
    natiyja = []
    for narx in narxlar:
        if narx < 10_000:
            natiyja.append(narx)
    return natiyja
print(arzonlar(4_000, 15_000, 7_000))
print(arzonlar(12_000))

# 4
def salomlash(ism, vaqt = "Xayrli kun"):
    print(f"{vaqt}, {ism}")
salomlash("Ali")
salomlash("Vali", "Xayrli tong")

# 5
def narx_hisobla(narx, soni=1, aksiya=False):
    """Mahsulotlar summasini hisoblaydi; aksiya bolsa va soni >= 3 bolsa, 1 ta narxi ayiriladi."""
    summa = narx *soni
    if aksiya and soni >= 3:
        summa -= narx
    return summa
print(narx_hisobla(5_000))
print(narx_hisobla(5_000, 3))
print(narx_hisobla(5_000, 3, True))
print(narx_hisobla(5_000, 2, True))

# 9) C
# 10) C
# 11) B
# 12) B
# 13) B