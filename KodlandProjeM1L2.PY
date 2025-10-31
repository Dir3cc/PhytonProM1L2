import random
karakterler = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
sifre = ""

def parola(uzunluk):
    global sifre
    for i in range(uzunluk):
        sifre += random.choice(karakterler)
        
uzunluksecme = input("Şifrenin uzunluğu ne kadar olsun istersiniz.")

parola(int(uzunluksecme))
print(sifre)