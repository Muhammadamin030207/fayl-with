# 1. 
while True:
    try:
        son = int(input("Son kiriting: "))
        break
    except ValueError:
        print("Faqat son kiriting!")
    finally:
        print("Amaliyot yakunlandi!")
# 2. 
son1,son2=map(int,input("Son kiriting: ").split(" "))

try:
    natija=son1/son2
except(ZeroDivisionError):
    print("Sonni nolga bo'lish mumkin emas")
except(NameError):
    print("Siz to'gri bo'lmagan o'zgaruvchi nomini kirititdingiz")
else:
    print(natija)
finally:
    print("Amaliyot yakunlandi")

# 3. 
list1 = [10, 20, 30, 40, 50]
try:
    indeks = int(input("Indeks kiriting: "))
    print("Qiymat:", list1[indeks])
except IndexError:
    print("Indeks listdan tashqarida!")
finally:
    print("Amaliyot yakunlandi!")

# 4. 
ism = input("Fayl nomi: ")
try:
    with open(ism, "r") as f:
        print(f.read())
except FileNotFoundError:
    print("Fayl topilmadi!")
finally:
    print("Amaliyot yakunlandi!")
# 5. 
try:
    natija = son + "salom mening yoshim 15 da"
except TypeError:
    print("Son bilan matnni qo'shib bo'lmaydi!")
finally:
    print("Amaliyot yakunlandi!")