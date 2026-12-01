# C-1
san = 1
while san <= 10:
    print(san)
    san = san + 1

# C-2
san = 1
while san <= 20:
    if san % 2 == 0:
        print(san)
    san = san + 1

# C-3
san = 1
while san <= 5:
    kvadrat = san ** 2
    print(f"{san} ning kvadrati: {kvadrat}")
    san = san + 1

# C-4
san = 10
while san >= 1:
    print(san)
    san = san - 1

# C-5
while True:
    san = int(input("San kiriting: "))
    if san == 0:
        print("Dastur tamamlandi!")
        break
    elif san > 0:
        print("Musbat san")
    else: 
        print("Manfiy san")

# C-6
names = ["Ali", "Vali", "Sardor", "Aziz", "Malika"]
i = 0
while i < len(names):
    if names[i] == "Sardor":
        break
    print(names[i])
    i = i + 1

# C-7
numbers = [5, -3, 8, -1, 10, 4]
i = 0
while i < len(numbers):
    san = numbers[i]
    i = i + 1
    if san < 0:
        continue
    print(san)

# C-8
numbers = [10, 20, 30, 50, 40, 15]
jiyindi = 0
i = 0 
while i < len(numbers):
    jiyindi += numbers[i]
    print(jiyindi)
    if jiyindi > 100:
        print("Jiyindi 100 den asti!")
        break
    i = i + 1

# C-9
while True:
    print("1. Salom")
    print("2. Shigiw")

    tanlaw = input("Tanlang: ")

    if tanlaw == "1":
        print("Salom")
    elif tanlaw == "2":
        print("Dastur tamamlandi!")
        break

# C-10
sanlar = [10, -5, 20, 0, 30, -8, 40]
for san in sanlar:
    if san < 0:
        continue
    if san == 0:
        break
    print(san)
