# pair ou impair

nombre=int(input("entrer un nombre: "))
if nombre%2==0:
    print(f"{nombre} est pair")
else:
    print(f"{nombre} est impair")


n1=int(input("Entrer un nombre"))
if n1 %2==0:
    print(f"{n1} est pair")
else:
    print(f"{n1} est impair")




note = float(input("Note : "))
if note >= 10:
    print("Passable")
elif note >= 14:
    print("Bien")
else:
    print("Insuffisant")



note = float(input("Note : "))

# الشرط : النقطة بين 0 و 20 (شاملة 0 و 20)
if 0 <= note <= 20:
    print("Note valide")

# الشرط المعاكس : النقطة خارج [0, 20]
if note < 0 or note > 20:
    print("Note invalide")
