essai=0
while True:
    n= int(input(" Entrer nombre:"))
    essai=0+1
    if n>37:
        print("Trop grand")
    elif n<37:
        print("Trop petit") 
    else:
        print("Bravo, trouvé en {essaie} essaie")
        break