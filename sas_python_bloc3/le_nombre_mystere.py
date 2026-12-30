secret=37
essaie=0
while True:
    n= int(input(" Entrer nombre:"))
    essai=0+1
    if n>secret:
        print("Trop grand")
    elif n<secret:
        print("Trop petit") 
    else:
        print(f"bravo,en {essaie} essaie")
        break