# H-1
login = "admin"
if login == "admin":
    print("Xosh keldiniz!")
else:
    print("Login qate!")

# H-2
num = -15
if num > 0:
    print("Ulken")
elif num < 0:
    print("Kishi")
else:
    print("Nol")

# H-3
num = 24
if num % 2 == 0:
    print("Jup san")
else:
    print("Taq san")

# H-4
age = 16
if 0 <= age <= 12:
    print("Bala")
elif 13 <= age <= 17:
    print("Jas ospirim")
elif 18 <= age <= 59:
    print("Ulken")
else:
    print("Kekse")

# H-5
txt = "Programming"
if len(txt) > 10:
    print("Uzin tekst")
elif len(txt) > 5:
    print("Ortasha tekst")
else:
    print("Qisqa tekst")

# H-6
temp = 28
if temp < 0:
    print("Suwiq")
elif 0 <= temp <= 20:
    print("Salqin")
elif 21 <= temp <= 35:
    print("Jilli")
else:
    print("Issi")

# H-7
fruits = ["Alma", "Anar", "Juzim", "Banan"]
if len(fruits) > 5:
    print("Kop element")
elif 3 >= len(fruits) >= 5:
    print("Ortasha")
else:
    print("Kem element")

# H-8
parol = "python12345"
if len(parol) >= 12:
    print("Kushli parol")
elif len(parol) >= 8:
    print("Ortasha parol")
else:
    print("Kuchsiz parol")

# H-9
numbers = [10, 20, 30, 15]
for number in numbers:
    if number > 100:
        print("Úlken")
    elif number > 50:
        print("O'rtacha")
    else:
        print("Kishi qosindi")

# H-10
login = "admin"
parol = "12345"
if login == "admin":
    if parol == "12345":
        print("Xosh keldiniz!")
    else:
        print("Parol naduris!")
else:
    print("Login qate!")

# H-11
product = True
price = 150000
if product:
    if price > 100000:
        print("Qimbat narse")
    else:
        print("Arzan narse")
else:
    print("Ol narse joq ")

# H-12
username = "python"
password = "123456"
role = "admin"

if username == "python":
  if password == "123456":
    if role == "admin":
      print("Admin panel")
    else:
      print("Apiwayi paydalaniwshi")
  else:
    print("Parol naduris")
else:
  print("Paydalaniwshi tabilmadi")

# H-13
sanlar = [2, 5, 8, 11, 14]
for san in sanlar:
    if san % 2 == 0:
        print(f"{san} - Jup")
    else:
        print(f"{san} - Taq")

# H-14
numbers = [10, -5, 0, 25, -8,]
for number in numbers:
    if number > 0:
        print(f"{number} - Musbat")
    elif number < 0:
        print(f"{number} - Manfiy")
    else: 
        print(f"{number} - Nol")

# H-15
fruits = ["Alma", "Banan", "Juzim", "Alma"]
for fruit in fruits:
    if fruit == "Alma":
        print(f"{fruit} - Qizil miywe")
    elif fruit == "Banan":
        print(f"{fruit} - Sari miywe")
    else:
        print(f"{fruit} - Basqa miywe")

# H-16
names = ["Ali", "Muhammed", "Vali", "Abdullah"]
for name in names:
  if len(name) > 7:
    print(f"{name} - Uzun ism")
  elif len(name) > 4:
    print(f"{name} - O'rtacha ism")
  else:
    print(f"{name} - Qisqa ism")
