# H-1
try:
    yosh = int(input("Jasinizdi kiriting: "))
    print(f"Sizdin jasiniz: {yosh}")
except ValueError:
    print("Xatelik: Iltimas, jasti tek gana san menen kiriting!")

# H-3
mevalar = ["olma", "banan", "anor", "uzum", "shaftoli"]
try:
    index = int(input("Index kiriting: "))
    print(f"Siz tanlagan meva {mevalar[index]}")
except IndexError:
    print("Xatolik: Bunday index mavjud emas! 0 dan 4 gacha son kiriting. ")
except ValueError:
    print("Xatolik: Iltimos, butun son kiting! ")

# H-4
joriy_yil = 2026
try:
    tugilgan_yil = int(input("Tug'ilgan yilingizni kiriting: "))
    if tugilgan_yil > joriy_yil:
        print("Tug'ilgan yil noto'g'ri")
    else:
        yosh = joriy_yil - tugilgan_yil
        print(f"Sizning yoshingiz: {yosh}")
except ValueError:
    print("Xatolik: Iltimos, yilni faqat son bilan kiriting!")

# H-5
qiymatlar = ['3', '0', '4', 'a', '0', 'a']
for element in qiymatlar:
    try:
        son = int(element)
        natija = 100 // son
        print(f"100 // {son} = {natija}")
    except ValueError:
        print(f"'{element}' - INT ga o'tkazib bo'lmaydi!")
    except ZeroDivisionError:
        print(f"{element} - Nolga bo'lish mumkin emas!")