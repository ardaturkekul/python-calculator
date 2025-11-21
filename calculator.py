def toplama(a, b):
    return a + b

def cikarma(a, b):
    return a - b

def carpma(a, b):
    return a * b

def bolme(a, b):
    if b == 0:
        return "Hata: Sıfıra bölme işlemi yapılamaz!"
    return a / b

print("=== Basit Hesap Makinesi ===")
print("1 - Toplama")
print("2 - Çıkarma")
print("3 - Çarpma")
print("4 - Bölme")

secim = input("Lütfen bir işlem seçin (1-4): ")

a = float(input("1. sayıyı girin: "))
b = float(input("2. sayıyı girin: "))

if secim == "1":
    print("Sonuç:", toplama(a, b))
elif secim == "2":
    print("Sonuç:", cikarma(a, b))
elif secim == "3":
    print("Sonuç:", carpma(a, b))
elif secim == "4":
    print("Sonuç:", bolme(a, b))
else:
    print("Geçersiz seçim yaptınız!")
