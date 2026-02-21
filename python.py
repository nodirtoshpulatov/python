#ism = input("ismingizni kiriting: ")
#print(ism.title())


#def new_func():
#    matn = input("matnni kiriting:  ")
#    matn = matn.lower()
#    if "a" in matn:
#      print("ha")
#  else :
 #     print("yoq")
#
#new_func()


#son = int(input("sonni kiriting: "))
#for i  in range(1,son+1,2):
#  print(i)

'''def new_func():
    parol = "parol123"
    trying = 3
    for i in range(1,trying+1):
      kode = input(f"attempt {i} ")
      if kode == parol:
        print("kirish")
        break
      else:
        print("xato")
    else:
        print("bloklandi")

new_func()'''



'''matn = input("matnni kiriting:  ")
eng_uzun = ""
soz = ""
matn = matn + " "
for i in matn:
  if  i != " ":
    soz = soz + i
  else:
    if len(eng_uzun) < len(soz):
      eng_uzun = soz
      soz = ""
      print(eng_uzun)
    else:
      soz = ""
print(eng_uzun)'''

'''matn = input("Matnni kiriting: ")
eng_uzun = ""
soz = ""
matn += " "  # oxirgi so'zni ham tekshirish uchun

for i in matn:
    if i != " ":
        soz += i
    else:
        if len(soz) > len(eng_uzun):
            eng_uzun = soz
            print(eng_uzun)
        soz = ""  # har doim bo'sh joydan keyin tozalash

print(eng_uzun)'''


'''soz = input("sozni kiriting: ")
palindrom = ""
for i in range(len(soz)-1,-1,-1):
    palindrom += soz[i]
print(palindrom)

if soz == palindrom:
    print("palindrom")'''


son = input("Son kiriting: ")
yigindi = 0

for raqam in son:
    yigindi += int(raqam)  # har bir belgi raqamga aylanadi va qo‘shiladi

print("Raqamlar yig'indisi:", yigindi)